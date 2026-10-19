from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "ci-profiles/databricks"


def test_databricks_profile_is_self_contained(tmp_path: Path):
    manifest = yaml.safe_load((PROFILE / "manifest.yaml").read_text(encoding="utf-8"))
    assert manifest["id"] == "databricks"
    targets = set()
    for item in manifest["files"]:
        target = tmp_path / item["target"]
        assert target not in targets
        targets.add(target)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PROFILE / item["source"], target)
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_validate_databricks.py"],
        cwd=tmp_path, capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    workflow = (tmp_path / ".github/workflows/validate-databricks.yml").read_text(encoding="utf-8")
    assert "python scripts/validate_databricks.py ." in workflow
    assert "contents: read" in workflow
    assert "secrets." not in workflow
    scanner = next(line for line in workflow.splitlines() if "docker run" in line)
    assert "gitleaks/gitleaks@sha256:" in scanner
    assert "dir --redact ." in scanner.split("#", 1)[0]


def test_databricks_materialization_and_missing_evidence(tmp_path: Path, monkeypatch):
    spec = importlib.util.spec_from_file_location("databricks_runtime", ROOT / "plugins/do-agent/runtime/do_agent.py")
    assert spec and spec.loader
    runtime = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runtime)
    (tmp_path / ".ai").mkdir()
    manifest = yaml.safe_load((PROFILE / "manifest.yaml").read_text(encoding="utf-8"))
    targets = [item["target"] for item in manifest["files"]]
    permissions = tmp_path / ".ai/permissions.yaml"
    permissions.write_text(yaml.safe_dump({"default": "deny", "read": targets, "write": targets}), encoding="utf-8")
    monkeypatch.setattr(runtime, "validate_project", lambda *_args, **_kwargs: {})
    platform = runtime.PlatformSnapshot(ROOT, "local", "main", "fixture")
    options = dict(project=tmp_path, confirmed_client="fixture", environment="dev", profile_id="databricks")
    with pytest.raises(runtime.DoAgentError, match="evidência"):
        runtime.ci_project(platform, **options)
    (tmp_path / "databricks.yml").write_text("bundle:\n  name: pilot\n", encoding="utf-8")
    plan = runtime.ci_project(platform, **options)
    assert plan["planned"] == targets and plan["evidence"]
    assert not (tmp_path / targets[0]).exists()
    approved = dict(approved_profile_id="databricks", expected_commit="fixture")
    with pytest.raises(runtime.DoAgentError, match="expected-commit"):
        runtime.ci_project(platform, **options, approved_profile_id="databricks", expected_commit="wrong")
    with pytest.raises(runtime.DoAgentError, match="PROD"):
        runtime.ci_project(platform, **(options | {"environment": "prod"}))
    assert runtime.ci_project(platform, **options, **approved)["created"] == targets
    assert runtime.ci_project(platform, **options, **approved)["preserved"] == targets
    conflict = tmp_path / targets[0]
    conflict.write_text("keep existing workflow", encoding="utf-8")
    assert runtime.ci_project(platform, **options)["conflicts"] == [targets[0]]
    with pytest.raises(runtime.DoAgentError):
        runtime.ci_project(platform, **options, **approved)
    assert conflict.read_text(encoding="utf-8") == "keep existing workflow"
    permissions.write_text("default: deny\nread: []\nwrite: []\n", encoding="utf-8")
    assert runtime.ci_project(platform, **options)["blocked"]
    with pytest.raises(runtime.DoAgentError):
        runtime.ci_project(platform, **options, **approved)
