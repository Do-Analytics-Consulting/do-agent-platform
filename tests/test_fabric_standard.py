from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

from scripts.scaffold_platform import agent_dependencies, deps

ROOT = Path(__file__).resolve().parents[1]
STANDARD = ROOT / "skills/microsoft-fabric/fabric-solution-standard"


def test_normative_reference_integrity() -> None:
    reference = STANDARD / "references/padrao_arquitetura_ms_fabric_agente_ia.md"
    manifest = yaml.safe_load((STANDARD / "references/manifest.yaml").read_text(encoding="utf-8"))

    assert hashlib.sha256(reference.read_bytes()).hexdigest().upper() == manifest["sha256"]
    assert "## 33. Checklist de validação do agente" in reference.read_text(encoding="utf-8")
    assert "## 34. Regras de reprovação automática" in reference.read_text(encoding="utf-8")


def test_all_fabric_skills_depend_on_normative_standard() -> None:
    for manifest_path in (ROOT / "skills/microsoft-fabric").glob("*/manifest.yaml"):
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
        if manifest["id"] != "fabric-solution-standard":
            assert "fabric-solution-standard" in manifest["dependencies"], manifest["id"]


def test_fabric_review_template_matches_contract() -> None:
    schema = json.loads((ROOT / "contracts/fabric-solution-review.schema.json").read_text(encoding="utf-8"))
    review = yaml.safe_load((ROOT / "templates/fabric-solution-review.yaml").read_text(encoding="utf-8"))

    assert not list(Draft202012Validator(schema).iter_errors(review))


def test_approved_status_rejects_caveats_or_unvalidated_rules() -> None:
    schema = json.loads((ROOT / "contracts/fabric-solution-review.schema.json").read_text(encoding="utf-8"))
    review = yaml.safe_load((ROOT / "templates/fabric-solution-review.yaml").read_text(encoding="utf-8"))
    invalid_review = deepcopy(review)
    invalid_review["status"] = "APROVADO"

    assert list(Draft202012Validator(schema).iter_errors(invalid_review))


def test_scaffold_preserves_normative_dependencies() -> None:
    standard_dependencies = deps("fabric-solution-standard", "microsoft-fabric")

    assert "fabric-solution-standard" not in standard_dependencies
    assert "fabric-solution-standard" in deps("fabric-lakehouse", "microsoft-fabric")
    assert "fabric-solution-standard" in agent_dependencies("fabric-data-engineering-agent")
