from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "ci-profiles/fabric"


def test_fabric_profile_is_self_contained(tmp_path: Path):
    manifest = yaml.safe_load((PROFILE / "manifest.yaml").read_text(encoding="utf-8"))
    assert manifest["id"] == "fabric"
    targets = set()
    for item in manifest["files"]:
        target = tmp_path / item["target"]
        assert target not in targets
        targets.add(target)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PROFILE / item["source"], target)
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_validate_fabric.py"],
        cwd=tmp_path, capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    workflow = (tmp_path / ".github/workflows/validate-fabric.yml").read_text(encoding="utf-8")
    assert "python scripts/validate_fabric.py ." in workflow
    assert "contents: read" in workflow
    assert "secrets." not in workflow
    assert "gitleaks/gitleaks@sha256:" in workflow


def test_fabric_materialization_and_missing_evidence(tmp_path: Path, monkeypatch):
    spec = importlib.util.spec_from_file_location("fabric_runtime", ROOT / "plugins/do-agent/runtime/do_agent.py")
    assert spec and spec.loader
    runtime = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runtime)
    (tmp_path / ".ai").mkdir()
    manifest = yaml.safe_load((PROFILE / "manifest.yaml").read_text(encoding="utf-8"))
    targets = [item["target"] for item in manifest["files"]]
    (tmp_path / ".ai/permissions.yaml").write_text(yaml.safe_dump({
        "default": "deny", "read": targets, "write": targets,
    }), encoding="utf-8")
    monkeypatch.setattr(runtime, "validate_project", lambda *_args, **_kwargs: {})
    platform = runtime.PlatformSnapshot(ROOT, "local", "main", "fixture")
    options = dict(project=tmp_path, confirmed_client="fixture", environment="dev", profile_id="fabric")
    with pytest.raises(runtime.DoAgentError, match="evidência"):
        runtime.ci_project(platform, **options)
    folder = tmp_path / "Notebook"
    folder.mkdir()
    (folder / ".platform").write_text(json.dumps({"metadata": {"type": "Notebook"}}), encoding="utf-8")
    plan = runtime.ci_project(platform, **options)
    assert plan["planned"] == targets and plan["evidence"]
    assert not (tmp_path / targets[0]).exists()
    approved = dict(approved_profile_id="fabric", expected_commit="fixture")
    assert runtime.ci_project(platform, **options, **approved)["created"] == targets
    assert runtime.ci_project(platform, **options, **approved)["preserved"] == targets
    (tmp_path / targets[0]).write_text("conflict", encoding="utf-8")
    assert runtime.ci_project(platform, **options)["conflicts"] == [targets[0]]
    with pytest.raises(runtime.DoAgentError, match="PROD"):
        runtime.ci_project(platform, **(options | {"environment": "prod"}))
    with pytest.raises(runtime.DoAgentError, match="expected-commit"):
        runtime.ci_project(platform, **options, approved_profile_id="fabric", expected_commit="wrong")
    (tmp_path / ".ai/permissions.yaml").write_text('default: deny\nread: []\nwrite: []', encoding="utf-8")
    assert runtime.ci_project(platform, **options)["blocked"]


def test_ci_scanners_keep_arguments_before_shell_comment():
    for profile, workflow_name in (("fabric", "validate-fabric.yml"), ("power-bi", "validate-pbip.yml")):
        workflow = (ROOT / "ci-profiles" / profile / "files/.github/workflows" / workflow_name).read_text(
            encoding="utf-8",
        )
        command = next(line for line in workflow.splitlines() if "docker run" in line)
        assert "dir --redact ." in command.split("#", 1)[0]

def test_known_item_without_platform_fails(tmp_path: Path):
    spec = importlib.util.spec_from_file_location("orphan_validator", PROFILE / "files/scripts/validate_fabric.py")
    assert spec and spec.loader
    validator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(validator)
    valid = tmp_path / "valid.Notebook"
    valid.mkdir()
    (valid / ".platform").write_text(json.dumps({
        "metadata": {"type": "Notebook", "displayName": "Valid"},
        "config": {"version": "2.0", "logicalId": "11111111-1111-1111-1111-111111111111"},
    }), encoding="utf-8")
    (valid / "notebook-content.py").write_text("print(1)", encoding="utf-8")
    orphan = tmp_path / "orphan.DataPipeline"
    orphan.mkdir()
    (orphan / "pipeline-content.json").write_text("invalid", encoding="utf-8")
    assert any("missing .platform" in error for error in validator.validate(tmp_path))
