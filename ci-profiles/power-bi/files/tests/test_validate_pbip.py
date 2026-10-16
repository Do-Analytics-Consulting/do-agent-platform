import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_pbip import validate


class ValidatePbipTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.write("sample.pbip", {"artifacts": [{"report": {"path": "sample.Report"}}]})
        self.write("sample.Report/definition.pbir",
                   {"datasetReference": {"byPath": {"path": "../sample.SemanticModel"}}})
        self.write("sample.SemanticModel/definition.pbism", {"version": "4.2"})
        self.write("sample.SemanticModel/definition/model.tmdl", "model Model\n")
        self.write("sample.Report/definition/pages/pages.json",
                   {"pageOrder": ["p1", "p2"], "activePageName": "p1", "landingPageName": "p1"})
        for name in ("p1", "p2"):
            self.write(f"sample.Report/definition/pages/{name}/page.json", {"name": name})

    def write(self, relative, value):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value if isinstance(value, str) else json.dumps(value), encoding="utf-8")

    def test_valid_project_and_consistent_page_deletion(self):
        self.assertEqual(len(validate(self.root)), 1)
        (self.root / "sample.Report/definition/pages/p2/page.json").unlink()
        (self.root / "sample.Report/definition/pages/p2").rmdir()
        self.write("sample.Report/definition/pages/pages.json",
                   {"pageOrder": ["p1"], "activePageName": "p1", "landingPageName": "p1"})
        self.assertEqual(len(validate(self.root)), 1)

    def test_stale_page_reference_fails(self):
        self.write("sample.Report/definition/pages/pages.json",
                   {"pageOrder": ["missing"], "activePageName": "missing"})
        with self.assertRaisesRegex(ValueError, "pageOrder differs"):
            validate(self.root)

    def test_stale_model_reference_fails(self):
        self.write("sample.Report/definition.pbir",
                   {"datasetReference": {"byPath": {"path": "../missing.SemanticModel"}}})
        with self.assertRaisesRegex(ValueError, "definition.pbism"):
            validate(self.root)


    def test_linked_model_file_cannot_leave_project(self):
        with tempfile.TemporaryDirectory() as outside:
            target = Path(outside) / "model.tmdl"
            target.write_text("model Outside\n", encoding="utf-8")
            link = self.root / "sample.SemanticModel/definition/model.tmdl"
            link.unlink()
            try:
                link.symlink_to(target)
            except (OSError, NotImplementedError) as exc:
                self.skipTest(f"symlink unavailable: {exc}")
            with self.assertRaisesRegex(ValueError, "path leaves project"):
                validate(self.root)

    def test_missing_landing_page_fails(self):
        self.write("sample.Report/definition/pages/pages.json",
                   {"pageOrder": ["p1", "p2"], "activePageName": "p1"})
        with self.assertRaisesRegex(ValueError, "landingPageName"):
            validate(self.root)
if __name__ == "__main__":
    unittest.main()
