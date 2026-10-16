from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "ci-profiles/power-bi"


def test_power_bi_ci_profile_is_self_contained(tmp_path: Path) -> None:
    manifest = yaml.safe_load((PROFILE / "manifest.yaml").read_text(encoding="utf-8"))
    assert manifest["id"] == "power-bi"
    targets = set()
    for item in manifest["files"]:
        source = PROFILE / item["source"]
        target = tmp_path / item["target"]
        assert source.is_file()
        assert target not in targets
        targets.add(target)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_validate_pbip.py"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    workflow = (tmp_path / ".github/workflows/validate-pbip.yml").read_text(encoding="utf-8")
    assert "python scripts/validate_pbip.py . --definitions" in workflow
    assert "dotnet run --project checks/tmdl/TmdlCheck.csproj" in workflow
    assert 'Version="19.118.3.0"' in (tmp_path / "checks/tmdl/TmdlCheck.csproj").read_text(encoding="utf-8")


def test_power_bi_profile_materializes_in_another_project(tmp_path: Path, monkeypatch) -> None:
    runtime_path = ROOT / "plugins/do-agent/runtime/do_agent.py"
    spec = importlib.util.spec_from_file_location("ci_runtime", runtime_path)
    assert spec and spec.loader
    runtime = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runtime)
    project = tmp_path / "second-project"
    (project / ".ai").mkdir(parents=True)
    (project / "report.pbip").write_text("{}", encoding="utf-8")
    manifest = yaml.safe_load((PROFILE / "manifest.yaml").read_text(encoding="utf-8"))
    targets = [item["target"] for item in manifest["files"]]
    (project / ".ai/permissions.yaml").write_text(yaml.safe_dump({
        "default": "deny", "read": targets, "write": targets,
    }), encoding="utf-8")
    monkeypatch.setattr(runtime, "validate_project", lambda *_args, **_kwargs: {})
    platform = runtime.PlatformSnapshot(ROOT, "local", "main", "fixture-commit")
    options = dict(project=project, confirmed_client="fixture", environment="dev", profile_id="power-bi")
    plan = runtime.ci_project(platform, **options)
    assert plan["planned"] == targets
    assert not plan["blocked"] and not plan["conflicts"]
    assert not (project / targets[0]).exists()
    applied = runtime.ci_project(platform, **options, approved_profile_id="power-bi", expected_commit="fixture-commit")
    assert applied["created"] == targets
    repeated = runtime.ci_project(platform, **options, approved_profile_id="power-bi", expected_commit="fixture-commit")
    assert repeated["preserved"] == targets
