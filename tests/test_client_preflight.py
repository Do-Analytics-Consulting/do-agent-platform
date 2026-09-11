from __future__ import annotations

import shutil
from pathlib import Path

import pytest
import yaml

from scripts.client_preflight import (
    ClientContextError,
    load_client_context,
    render_markdown,
)

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates/client-project"


def configured_project(tmp_path: Path) -> Path:
    project = tmp_path / "acme-data"
    shutil.copytree(TEMPLATE, project)
    config_path = project / ".ai/project.yaml"
    config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    config.update(client_id="acme", display_name="ACME", environment="dev")
    config_path.write_text(
        yaml.safe_dump(config, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    return project


def by_id(context: dict, capability_id: str) -> dict:
    return next(item for item in context["capabilities"] if item["id"] == capability_id)


def test_preflight_confirms_client_and_renders_effective_matrix(tmp_path: Path) -> None:
    context = load_client_context(configured_project(tmp_path), "acme", "dev")

    assert context["confirmation"]["confirmed"] is True
    assert by_id(context, "token-efficiency")["status_label"] == "Ativo"
    assert by_id(context, "brand")["status_label"] == "Ativo"
    fabric = by_id(context, "microsoft-fabric")
    assert fabric["configured_status"] == "planned"
    assert fabric["status_label"] == "Planejado"
    assert by_id(context, "databricks")["status_label"] == "Planejado"
    assert by_id(context, "power-bi")["status_label"] == "Planejado"
    assert by_id(context, "python")["status_label"] == "Planejado"
    markdown = render_markdown(context)
    assert "| Microsoft Fabric | Planejado |" in markdown
    assert "| Databricks | Planejado |" in markdown


def test_active_capability_is_blocked_when_agent_is_still_planned(tmp_path: Path) -> None:
    project = configured_project(tmp_path)
    capabilities_path = project / ".ai/capabilities.yaml"
    capabilities = yaml.safe_load(capabilities_path.read_text(encoding="utf-8"))
    fabric = next(item for item in capabilities["capabilities"] if item["id"] == "microsoft-fabric")
    fabric["status"] = "active"
    fabric["agent"] = "database-engineering-agent"
    fabric["mcp_servers"] = []
    capabilities_path.write_text(
        yaml.safe_dump(capabilities, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    agents_path = project / ".ai/agents.yaml"
    agents = yaml.safe_load(agents_path.read_text(encoding="utf-8"))
    agents["enabled"].append("database-engineering-agent")
    agents_path.write_text(yaml.safe_dump(agents, sort_keys=False, allow_unicode=True), encoding="utf-8")

    context = load_client_context(project, "acme", "dev")

    blocked = by_id(context, "microsoft-fabric")
    assert blocked["status_label"] == "Bloqueado"
    assert "ainda planned" in blocked["notes"]


def test_preflight_blocks_client_mismatch(tmp_path: Path) -> None:
    with pytest.raises(ClientContextError, match="diverge"):
        load_client_context(configured_project(tmp_path), "beta", "dev")


def test_preflight_blocks_environment_mismatch(tmp_path: Path) -> None:
    with pytest.raises(ClientContextError, match="ambiente confirmado"):
        load_client_context(configured_project(tmp_path), "acme", "hml")


def test_active_capability_is_blocked_without_enabled_agent(tmp_path: Path) -> None:
    project = configured_project(tmp_path)
    capabilities_path = project / ".ai/capabilities.yaml"
    capabilities = yaml.safe_load(capabilities_path.read_text(encoding="utf-8"))
    fabric = next(item for item in capabilities["capabilities"] if item["id"] == "microsoft-fabric")
    fabric["status"] = "active"
    fabric["mcp_servers"] = []
    capabilities_path.write_text(
        yaml.safe_dump(capabilities, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )

    context = load_client_context(project, "acme", "dev")

    fabric = by_id(context, "microsoft-fabric")
    assert fabric["status_label"] == "Bloqueado"
    assert "não habilitado" in fabric["notes"]
