from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/validate_databricks.py"
spec = importlib.util.spec_from_file_location("validate_databricks", SCRIPT)
assert spec and spec.loader
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class DatabricksValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.data = {"bundle": {"name": "pilot"}, "resources": {"jobs": {"job": {"tasks": [
            {"task_key": "first", "notebook_task": {"notebook_path": "src/main.py"}},
            {"task_key": "second", "depends_on": [{"task_key": "first"}],
             "spark_python_task": {"python_file": "src/main.py"}},
        ]}}}}
        self.write("src/main.py", "raise RuntimeError('never execute')")

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def check(self):
        self.write("databricks.yml", yaml.safe_dump(self.data))
        return validator.validate(self.root)

    def test_valid_and_relative_multifile(self):
        self.assertEqual(self.check(), [])
        jobs = self.data.pop("resources")
        for task in jobs["jobs"]["job"]["tasks"]:
            config = task.get("notebook_task", task.get("spark_python_task"))
            config[next(iter(config))] = "../src/main.py"
        self.write("resources/jobs.yml", yaml.safe_dump({"resources": jobs}))
        self.data["include"] = ["resources/*.yml"]
        self.data["targets"] = {"dev": {"mode": "development"}}
        self.assertEqual(self.check(), [])

    def test_missing_bundle_and_invalid_yaml(self):
        self.assertTrue(validator.validate(self.root))
        for content in ("[]", "bundle: [", "bundle: {}", "bundle: {name: one, name: two}"):
            with self.subTest(content=content):
                self.write("databricks.yml", content)
                self.assertTrue(validator.validate(self.root))

    def test_missing_includes_and_files(self):
        for includes in ("resources/*.yml", ["missing/*.yml"], [None]):
            self.data["include"] = includes
            self.assertTrue(self.check())
        self.data.pop("include")
        (self.root / "src/main.py").unlink()
        self.assertTrue(self.check())

    def test_duplicate_unknown_dependency_and_cycle(self):
        tasks = self.data["resources"]["jobs"]["job"]["tasks"]
        tasks[1]["task_key"] = "first"
        self.assertTrue(self.check())
        tasks[1]["task_key"] = "second"
        tasks[1]["depends_on"] = [{"task_key": "unknown"}]
        self.assertTrue(self.check())
        tasks[1]["depends_on"] = [{"task_key": "first"}]
        tasks[0]["depends_on"] = [{"task_key": "second"}]
        self.assertTrue(any("cycle" in error for error in self.check()))

    def test_targets_resources_explicitly_unsupported(self):
        self.data["targets"] = {"dev": {"resources": {"jobs": {}}}}
        self.assertTrue(any("unsupported" in error.lower() for error in self.check()))

    def test_dynamic_python_configuration_is_explicitly_unsupported(self):
        for config in ({"python": {"resources": ["generator:resources"]}},
                       {"python": {"mutators": ["generator:mutate"]}},
                       {"experimental": {"python": {"resources": ["generator:resources"]}}}):
            for location in ("root", "include", "target"):
                with self.subTest(config=config, location=location):
                    self.data.pop("python", None)
                    self.data.pop("experimental", None)
                    self.data.pop("include", None)
                    self.data.pop("targets", None)
                    if location == "root":
                        self.data.update(config)
                    elif location == "include":
                        self.data["include"] = ["resources/dynamic.yml"]
                        self.write("resources/dynamic.yml", yaml.safe_dump(config))
                    else:
                        self.data["targets"] = {"dev": config}
                    self.assertTrue(any("unsupported" in error.lower() and "python" in error.lower()
                                        for error in self.check()))

    def test_escape_remote_and_substitution(self):
        task = self.data["resources"]["jobs"]["job"]["tasks"][0]
        for path in ("../outside.py", "/Workspace/main", "dbfs:/main.py", "${var.path}", "C:\\main.py"):
            task["notebook_task"]["notebook_path"] = path
            with self.subTest(path=path):
                self.assertTrue(self.check())
        task["notebook_task"] = {"notebook_path": "src/main.py", "source": "GIT"}
        self.assertTrue(self.check())
        self.data["include"] = ["../*.yml"]
        self.assertTrue(self.check())

    def test_links_rejected_before_read(self):
        self.check()
        source = self.root / "databricks.yml"
        with patch.object(Path, "is_symlink", autospec=True, side_effect=lambda p: p == source):
            with patch.object(Path, "read_text", side_effect=AssertionError("must not read")):
                self.assertTrue(validator.validate(self.root))

    def test_nested_include_and_linked_references(self):
        self.data["include"] = ["resources/*.yml"]
        self.write("resources/nested.yml", "include: ['nested/*.yaml']")
        self.write("nested/config.yaml", "variables: {}")
        self.assertEqual(self.check(), [])
        self.write("resources/nested.yml", "include: ['../outside.yaml']")
        self.assertTrue(self.check())
        self.write("resources/nested.yml", "variables: {}")
        for linked in (self.root / "src", self.root / "resources/nested.yml"):
            with self.subTest(linked=linked):
                with patch.object(Path, "is_symlink", autospec=True, side_effect=lambda p, linked=linked: p == linked):
                    self.assertTrue(self.check())
        if hasattr(Path, "is_junction"):
            with patch.object(Path, "is_junction", autospec=True,
                              side_effect=lambda p: p == self.root / "src"):
                self.assertTrue(self.check())

    def test_malformed_targets_and_dependencies(self):
        for targets in ([], {"dev": None}):
            self.data["targets"] = targets
            self.assertTrue(self.check())
        self.data.pop("targets")
        task = self.data["resources"]["jobs"]["job"]["tasks"][0]
        for dependencies in (None, {}, [None], [{"task_key": []}]):
            task["depends_on"] = dependencies
            self.assertTrue(self.check())

    def test_malformed_types_unsupported_resources_and_tasks(self):
        for resources in ([], {"pipelines": {}}, {"jobs": []}, {"jobs": {"bad": []}},
                          {"jobs": {"bad": {"tasks": [None]}}},
                          {"jobs": {"bad": {"tasks": [{"task_key": "x", "sql_task": {}}]}}}):
            self.data["resources"] = resources
            with self.subTest(resources=resources):
                self.assertTrue(self.check())

    def test_errors_do_not_echo_yaml_values(self):
        secret = "sensitive-test-value"
        self.write("databricks.yml", "bundle: [" + secret)
        self.assertNotIn(secret, " ".join(validator.validate(self.root)))


if __name__ == "__main__":
    unittest.main()
