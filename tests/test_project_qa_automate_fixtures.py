from __future__ import annotations

import json
from pathlib import Path

import pytest

FIXTURES = Path(__file__).resolve().parents[1] / "evidence/qa-automation-agent/fixtures"


@pytest.mark.parametrize("revision", ["defect", "fixed"])
def test_cloud_snapshots_preserve_success_status_and_destination_difference(revision: str) -> None:
    root = FIXTURES / "power-automate-cloud" / revision
    definition = json.loads((root / "definition.json").read_text(encoding="utf-8"))
    run = json.loads((root / "run-evidence.json").read_text(encoding="utf-8"))
    assert definition["synthetic"] is run["synthetic"] is True
    assert "not_importable_export" in definition["provenance"]
    assert "not_service_history" in run["provenance"]
    assert definition["flow_id"] == run["flow_id"]
    assert definition["revision"] == run["flow_revision"]
    assert run["destination_observation"]["correlated_run_id"] == run["run_id"]
    assert run["environment"] == definition["environment"] == "dev"
    assert run["status"] == run["actions"][0]["status"] == "Succeeded"
    source = definition["actions"][0]["order_id_source"]
    written_order = run["actions"][0]["inputs"]["order_id"]
    assert written_order == definition["trigger"]["body"][source]
    destination = run["destination_observation"]["records"]
    assert len(destination) == 1
    assert destination[0]["order_id"] == written_order
    assert destination[0]["record_id"] == run["actions"][0]["outputs"]["record_id"]
    assert (written_order == definition["trigger"]["body"]["order_id"]) is (revision == "fixed")


@pytest.mark.parametrize("revision", ["defect", "fixed"])
def test_desktop_snapshots_preserve_action_cause_destination_and_mode_limit(revision: str) -> None:
    root = FIXTURES / "power-automate-desktop" / revision
    definition = json.loads((root / "definition.json").read_text(encoding="utf-8"))
    run = json.loads((root / "run-evidence.json").read_text(encoding="utf-8"))
    assert definition["synthetic"] is run["synthetic"] is True
    assert "not_robin_or_importable_export" in definition["provenance"]
    assert "not_machine_history" in run["provenance"]
    assert definition["flow_id"] == run["flow_id"]
    assert definition["revision"] == run["flow_revision"]
    assert run["destination_observation"]["correlated_run_id"] == run["desktop_run_id"]
    assert run["cloud_parent_run_id"].startswith("synthetic-cloud-parent-")
    assert run["machine_id"] == "synthetic-machine-01" and run["mode"] == "attended"
    assert run["pad_version"] is None and run["pad_version_evidence"] == "not_measured_synthetic_fixture"
    actions = definition["subflows"][0]["actions"]
    first, second = run["actions"]
    assert first["subflow"] == second["subflow"] == definition["subflows"][0]["name"]
    assert first["index"] == actions[0]["index"] == second["index"] - 1
    assert first["selector_label"] == actions[0]["selector_label"]
    destination = run["destination_observation"]["records"]
    if revision == "defect":
        assert first["selector_label"] not in run["ui_observation"]["labels"]
        assert run["status"] == first["status"] == "Failed"
        assert first["error_code"] == "ElementNotFound" and first["output"] is None
        assert second["status"] == "Skipped" and second["input"] is None and destination == []
    else:
        assert run["status"] == first["status"] == second["status"] == "Succeeded"
        assert first["output"] == run["ui_observation"]["labels"][first["selector_label"]]
        assert second["input"] == first["output"] == definition["input_order_id"]
        assert destination == [{"order_id": definition["input_order_id"]}]
