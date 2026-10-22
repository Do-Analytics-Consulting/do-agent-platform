from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "evidence/qa-automation-agent/fixtures"


@pytest.mark.parametrize("revision,returncode", [("defect", 1), ("fixed", 0)])
def test_power_bi_snapshots_detect_stale_page_order(revision: str, returncode: int) -> None:
    result = subprocess.run(
        [
            sys.executable, "-B", str(ROOT / "ci-profiles/power-bi/files/scripts/validate_pbip.py"),
            str(FIXTURES / "power-bi" / revision),
        ],
        capture_output=True, text=True, check=False,
    )
    output = result.stdout + result.stderr
    assert result.returncode == returncode, output
    if revision == "defect":
        assert "pageOrder differs from page files" in output
    else:
        assert "PBIP OK: 1 semantic model definition(s)" in output


@pytest.mark.parametrize("revision,returncode", [("defect", 1), ("fixed", 0)])
def test_databricks_snapshots_detect_unknown_dependency(revision: str, returncode: int) -> None:
    result = subprocess.run(
        [
            sys.executable, "-B", str(ROOT / "ci-profiles/databricks/files/scripts/validate_databricks.py"),
            str(FIXTURES / "databricks" / revision),
        ],
        capture_output=True, text=True, check=False,
    )
    output = result.stdout + result.stderr
    assert result.returncode == returncode, output
    if revision == "defect":
        assert "depends_on references unknown task_key" in output
        assert len(output.splitlines()) == 1
    else:
        assert "Databricks static checks passed" in output
        assert "no schema, runtime or remote validation" in output
    assert "RuntimeError: Synthetic notebook; do not execute" not in output
    assert (FIXTURES / "databricks/defect/src/main.py").read_bytes() == (
        FIXTURES / "databricks/fixed/src/main.py"
    ).read_bytes()
