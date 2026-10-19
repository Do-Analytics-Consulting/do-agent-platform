from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/validate_fabric.py"
spec = importlib.util.spec_from_file_location("validate_fabric", SCRIPT)
assert spec and spec.loader
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class FabricValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def item(self, kind="Notebook", name="item", logical_id="11111111-1111-1111-1111-111111111111"):
        folder = self.root / name
        folder.mkdir()
        self.platform(folder, kind, logical_id)
        if kind == "Notebook":
            (folder / "notebook-content.py").write_text("%%sql\nSELECT 1", encoding="utf-8")
        elif kind == "DataPipeline":
            (folder / "pipeline-content.json").write_text('{"properties": {}}', encoding="utf-8")
        return folder

    def platform(self, folder, kind, logical_id):
        (folder / ".platform").write_text(json.dumps({
            "metadata": {"type": kind, "displayName": "Example"},
            "config": {"version": "2.0", "logicalId": logical_id},
        }), encoding="utf-8")

    def test_notebook_magics_and_empty_pipeline_are_valid(self):
        self.item()
        folder = self.item("DataPipeline", "pipeline", "22222222-2222-2222-2222-222222222222")
        self.assertEqual(validator.validate(self.root), [])
        (folder / "pipeline-content.json").write_text('{"properties":{"activities":[]}}', encoding="utf-8")
        self.assertEqual(validator.validate(self.root), [])

    def test_missing_items_metadata_and_duplicate_ids_fail(self):
        self.assertTrue(validator.validate(self.root))
        folder = self.item()
        self.item(name="duplicate")
        self.assertTrue(any("logicalId" in error for error in validator.validate(self.root)))
        (folder / ".platform").write_text("[]", encoding="utf-8")
        self.assertTrue(validator.validate(self.root))

    def test_unsupported_type_and_legacy_fail(self):
        folder = self.item("Lakehouse")
        self.assertTrue(any("unsupported" in error for error in validator.validate(self.root)))
        (folder / "item.metadata.json").write_text("{}", encoding="utf-8")
        self.assertTrue(any("legacy" in error for error in validator.validate(self.root)))

    def test_notebook_missing_empty_and_invalid_ipynb_fail(self):
        folder = self.item()
        content = folder / "notebook-content.py"
        content.write_text("", encoding="utf-8")
        self.assertTrue(validator.validate(self.root))
        content.unlink()
        self.assertTrue(validator.validate(self.root))
        ipynb = folder / "notebook-content.ipynb"
        ipynb.write_text('{"cells": {}}', encoding="utf-8")
        self.assertTrue(validator.validate(self.root))
        ipynb.write_text('{"cells": []}', encoding="utf-8")
        self.assertEqual(validator.validate(self.root), [])

    def test_pipeline_malformed_activities_fail(self):
        folder = self.item("DataPipeline")
        content = folder / "pipeline-content.json"
        for data in ({}, {"properties": []}, {"properties": {"activities": {}}},
                     {"properties": {"activities": [{"name": "x", "type": "Wait"}]}}):
            with self.subTest(data=data):
                content.write_text(json.dumps(data), encoding="utf-8")
                self.assertTrue(validator.validate(self.root))
        content.write_text(json.dumps({"properties": {"activities": [
            {"name": "x", "type": "FutureActivity", "typeProperties": {}}
        ]}}), encoding="utf-8")
        self.assertEqual(validator.validate(self.root), [])

    def test_link_fails_before_reading_content(self):
        folder = self.item()
        source = folder / "notebook-content.py"
        with patch.object(Path, "is_symlink", autospec=True, side_effect=lambda path: path == source):
            with patch.object(validator, "read_object", side_effect=AssertionError("must not read content")) as read:
                errors = validator.validate(self.root)
        self.assertTrue(any("unsupported link/junction" in error for error in errors))
        read.assert_not_called()

    def test_version_and_id_are_required(self):
        folder = self.item()
        data = json.loads((folder / ".platform").read_text(encoding="utf-8"))
        del data["config"]["version"]
        (folder / ".platform").write_text(json.dumps(data), encoding="utf-8")
        self.assertTrue(validator.validate(self.root))
        self.platform(folder, "Notebook", "invalid")
        self.assertTrue(validator.validate(self.root))


if __name__ == "__main__":
    unittest.main()
