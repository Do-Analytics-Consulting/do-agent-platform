from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "evidence/qa-automation-agent/fixtures"


@pytest.mark.parametrize("revision,returncode", [("defect", 1), ("fixed", 0)])
def test_python_snapshots_detect_defect_and_preserve_regressions(revision: str, returncode: int) -> None:
    result = subprocess.run(
        [sys.executable, "-B", "-m", "unittest", "discover", "-v"],
        cwd=FIXTURES / "python" / revision,
        capture_output=True,
        text=True,
        check=False,
    )
    output = result.stdout + result.stderr
    assert result.returncode == returncode, output
    assert "Ran 3 tests" in output
    assert "test_accents_and_edges" in output and "test_empty" in output
    if revision == "defect":
        assert "FAIL: test_internal_whitespace" in output
        assert "FAILED (failures=1)" in output
    else:
        assert output.rstrip().endswith("OK")
    assert (FIXTURES / "python/defect/test_labels.py").read_bytes() == (
        FIXTURES / "python/fixed/test_labels.py"
    ).read_bytes()


@pytest.mark.parametrize("revision,returncode", [("defect", 1), ("fixed", 0)])
def test_fabric_snapshots_detect_duplicate_identity(revision: str, returncode: int) -> None:
    result = subprocess.run(
        [
            sys.executable,
            "-B",
            str(ROOT / "ci-profiles/fabric/files/scripts/validate_fabric.py"),
            str(FIXTURES / "fabric" / revision),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    output = result.stdout + result.stderr
    assert result.returncode == returncode, output
    if revision == "defect":
        assert "duplicate logicalId" in output
        assert len(output.splitlines()) == 1
    else:
        assert "Fabric static checks passed" in output
        assert "no runtime or remote validation" in output


def test_exported_behavior_evidence_matches_recorded_bytes() -> None:
    root = (ROOT / "evidence/qa-automation-agent/behavior").resolve()
    hashes = json.loads((root / "export-sha256.json").read_text(encoding="utf-8"))
    assert isinstance(hashes, dict) and hashes
    for relative_name, expected in hashes.items():
        relative = Path(relative_name)
        assert not relative.is_absolute() and ".." not in relative.parts, relative_name
        path = (root / relative).resolve()
        assert path.is_relative_to(root) and path.is_file(), relative_name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, relative_name
    for version in ("v1", "v2"):
        candidate = json.loads((root / version / "candidate-sha256.json").read_text(encoding="utf-8"))
        budget = root / version / "contract/budget-config.yaml"
        assert candidate[".ai/token-budget.yaml"] == hashlib.sha256(budget.read_bytes()).hexdigest(), version
