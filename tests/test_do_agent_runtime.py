from __future__ import annotations

import importlib.util
import shutil
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_PATH = ROOT / "plugins/do-agent/runtime/do_agent.py"


def load_runtime():
    spec = importlib.util.spec_from_file_location("do_agent_runtime", RUNTIME_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("não foi possível carregar o runtime do-agent")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def snapshot(tmp_path: Path):
    runtime = load_runtime()
    platform = tmp_path / "platform"
    shutil.copytree(ROOT / "templates", platform / "templates")
    shutil.copytree(ROOT / "scripts", platform / "scripts")
    shutil.copytree(ROOT / "contracts", platform / "contracts")
    shutil.copytree(ROOT / "mcp", platform / "mcp")
    shutil.copytree(ROOT / "agents", platform / "agents")
    shutil.copytree(ROOT / "skills", platform / "skills")
    shutil.copytree(ROOT / "adapters", platform / "adapters")
    shutil.copy2(ROOT / "catalog.yaml", platform / "catalog.yaml")
    return runtime.PlatformSnapshot(
        path=platform,
        repository="https://github.com/Do-Analytics-Consulting/do-agent-platform.git",
        ref="main",
        commit="abc123",
    )


def test_init_creates_governed_project_from_platform_snapshot(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "new-project"

    result = runtime.bootstrap_project(
        snapshot(tmp_path),
        project=project,
        mode="init",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
    )

    project_config = yaml.safe_load((project / ".ai/project.yaml").read_text(encoding="utf-8"))
    platform_config = yaml.safe_load((project / ".ai/agent-platform.yaml").read_text(encoding="utf-8"))
    assert project_config["client_id"] == "acme"
    assert project_config["display_name"] == "ACME"
    assert project_config["environment"] == "dev"
    assert platform_config["repository"].startswith("https://github.com/")
    assert platform_config["ref"] == "main"
    assert platform_config["commit"] == "abc123"
    assert (project / "AGENTS.md").is_file()
    assert result["created"] == [".ai", "AGENTS.md"]


def test_plan_maps_explicit_intent_without_changing_empty_project(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "new-project"
    project.mkdir()

    result = runtime.plan_project_intent(
        snapshot(tmp_path),
        "Projeto Databricks com dados do Google Drive, modelagem de dados completa e visuais.",
        project,
    )

    databricks = next(item for item in result["proposals"] if item["capability_id"] == "databricks")
    database = next(item for item in result["proposals"] if item["capability_id"] == "database")
    assert databricks["readiness"] == "planned"
    assert database["readiness"] == "planned"
    assert {item["id"] for item in result["gaps"]} == {"google-drive-ingestion", "report-visuals"}
    assert list(project.iterdir()) == []


def test_init_records_explicit_intent_for_later_confirmed_composition(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "new-project"

    result = runtime.bootstrap_project(
        snapshot(tmp_path),
        project=project,
        mode="init",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
        intent="Criar um modelo semântico Power BI.",
    )

    intent = yaml.safe_load((project / ".ai/project-intent.yaml").read_text(encoding="utf-8"))
    assert intent["summary"] == "Criar um modelo semântico Power BI."
    assert intent["proposed_capabilities"] == ["power-bi"]
    assert result["intent"]["proposals"][0]["capability_id"] == "power-bi"


def test_bootstrap_refuses_to_overwrite_existing_ai_directory(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "existing-project"
    (project / ".ai").mkdir(parents=True)
    marker = project / ".ai/keep.txt"
    marker.write_text("preserve", encoding="utf-8")

    with pytest.raises(runtime.DoAgentError, match="já possui .ai"):
        runtime.bootstrap_project(
            snapshot(tmp_path),
            project=project,
            mode="adopt",
            client_id="acme",
            display_name="ACME",
            environment="dev",
            confirmed_client="acme",
        )

    assert marker.read_text(encoding="utf-8") == "preserve"


def test_adopt_preserves_existing_agents_file(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "existing-project"
    project.mkdir()
    agents = project / "AGENTS.md"
    agents.write_text("# Existing rules\n", encoding="utf-8")
    (project / "app.py").write_text("print('ok')\n", encoding="utf-8")

    result = runtime.bootstrap_project(
        snapshot(tmp_path),
        project=project,
        mode="adopt",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
    )

    assert agents.read_text(encoding="utf-8") == "# Existing rules\n"
    assert result["created"] == [".ai"]
    assert result["preserved"] == ["AGENTS.md"]


def test_resolve_returns_only_requested_effectively_active_capability(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "new-project"
    runtime.bootstrap_project(
        platform,
        project=project,
        mode="init",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
    )

    context = runtime.resolve_context(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["token-efficiency"],
        task="Planejar a execução com contexto conciso",
    )

    assert context["platform"]["commit"] == "abc123"
    assert context["task"] == "Planejar a execução com contexto conciso"
    assert [item["id"] for item in context["capabilities"]] == ["token-efficiency"]
    assert context["agents"] == ["delivery-orchestrator-agent"]
    assert context["skills"] == ["do-context-retrieval", "do-context-compression", "do-concise-delivery"]
    assert context["mcp_servers"] == []


def test_resolve_blocks_configured_active_capability_when_agent_is_planned(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "new-project"
    runtime.bootstrap_project(
        platform,
        project=project,
        mode="init",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
    )

    with pytest.raises(runtime.DoAgentError, match="não está ativa: Bloqueado"):
        runtime.resolve_context(
            platform,
            project=project,
            confirmed_client="acme",
            environment="dev",
            capability_ids=["microsoft-fabric"],
            task="Criar um pipeline no Fabric",
        )


def test_resolve_blocks_disabled_capability(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "new-project"
    runtime.bootstrap_project(
        platform,
        project=project,
        mode="init",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
    )

    with pytest.raises(runtime.DoAgentError, match="não está ativa"):
        runtime.resolve_context(
            platform,
            project=project,
            confirmed_client="acme",
            environment="dev",
            capability_ids=["databricks"],
            task="Criar um job Databricks",
        )


def test_discover_detects_power_bi_from_pbix_and_context(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "power-bi-project"
    project.mkdir()
    (project / "report.pbix").write_bytes(b"fake-pbix")
    (project / "CONTEXT.md").write_text("Modelo Power BI com medidas DAX.", encoding="utf-8")

    result = runtime.discover_project(snapshot(tmp_path), project)

    proposal = result["proposals"][0]
    assert proposal["capability_id"] == "power-bi"
    assert proposal["confidence"] == "high"
    assert proposal["requires_confirmation"] is True
    assert any(item["path"] == "report.pbix" for item in proposal["evidence"])


def test_discover_does_not_propose_power_bi_without_evidence(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "python-project"
    project.mkdir()
    (project / "app.py").write_text("print('ok')\n", encoding="utf-8")
    (project / "notes.md").write_text("Revenue, rectangular layout and interactive behavior.\n", encoding="utf-8")
    (project / ".claude/skills/powerbi").mkdir(parents=True)
    (project / ".claude/skills/powerbi/SKILL.md").write_text("Power BI with DAX and TMDL.\n", encoding="utf-8")

    result = runtime.discover_project(snapshot(tmp_path), project)

    assert result["proposals"] == []


def test_discover_uses_generic_profiles_and_reports_platform_readiness(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "databricks-project"
    project.mkdir()
    (project / "databricks.yml").write_text("bundle:\n  name: analytics\n", encoding="utf-8")

    result = runtime.discover_project(platform, project)

    proposal = next(item for item in result["proposals"] if item["capability_id"] == "databricks")
    assert proposal["confidence"] == "high"
    assert proposal["readiness"] == "planned"
    assert "databricks-data-engineering-agent" in proposal["blockers"][0]


def test_compose_blocks_detected_but_planned_capability_without_mutation(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "databricks-project"
    project.mkdir()
    (project / "databricks.yml").write_text("bundle:\n  name: analytics\n", encoding="utf-8")
    runtime.bootstrap_project(
        platform,
        project=project,
        mode="adopt",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
    )
    original = (project / ".ai/capabilities.yaml").read_text(encoding="utf-8")

    with pytest.raises(runtime.DoAgentError, match="detectada, mas ainda planned"):
        runtime.compose_project(
            platform,
            project=project,
            confirmed_client="acme",
            environment="dev",
            capability_ids=["databricks"],
        )

    assert (project / ".ai/capabilities.yaml").read_text(encoding="utf-8") == original
    assert not (project / ".agents").exists()
    assert not (project / ".codex").exists()


def test_compose_materializes_confirmed_power_bi_context(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "power-bi-project"
    project.mkdir()
    (project / "report.pbix").write_bytes(b"fake-pbix")
    runtime.bootstrap_project(
        platform,
        project=project,
        mode="adopt",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
    )

    result = runtime.compose_project(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["power-bi"],
    )

    capabilities = yaml.safe_load((project / ".ai/capabilities.yaml").read_text(encoding="utf-8"))
    power_bi = next(item for item in capabilities["capabilities"] if item["id"] == "power-bi")
    assert power_bi["status"] == "active"
    assert "power-bi-tmdl-standard" in power_bi["skills"]
    assert power_bi["mcp_servers"] == ["power-bi-local"]
    assert (project / ".agents/skills/power-bi-modeling/SKILL.md").is_file()
    assert (project / ".agents/skills/do-security/SKILL.md").is_file()
    assert (project / ".codex/agents/power-bi-semantic-model-agent.toml").is_file()
    assert (project / ".ai/resolved-context.yaml").is_file()
    assert result["new_task_required"] is True

    resolved = runtime.resolve_context(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["power-bi"],
        task="Revisar as medidas DAX",
    )
    assert resolved["agents"] == ["power-bi-semantic-model-agent"]
    assert "power-bi-modeling" in resolved["skills"]
    assert resolved["mcp_servers"] == ["power-bi-local"]


def test_compose_materializes_ready_capability_from_registered_intent(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "power-bi-project"
    runtime.bootstrap_project(
        platform,
        project=project,
        mode="init",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
        intent="Criar um modelo semântico Power BI.",
    )

    result = runtime.compose_project(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["power-bi"],
    )

    assert result["intent"]["proposals"][0]["capability_id"] == "power-bi"
    assert (project / ".agents/skills/power-bi-modeling/SKILL.md").is_file()


def test_compose_refuses_undetected_capability_without_mutation(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "python-project"
    project.mkdir()
    (project / "app.py").write_text("print('ok')\n", encoding="utf-8")
    runtime.bootstrap_project(
        platform,
        project=project,
        mode="adopt",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
    )
    original = (project / ".ai/capabilities.yaml").read_text(encoding="utf-8")

    with pytest.raises(runtime.DoAgentError, match="sem evidência detectada"):
        runtime.compose_project(
            platform,
            project=project,
            confirmed_client="acme",
            environment="dev",
            capability_ids=["power-bi"],
        )

    assert (project / ".ai/capabilities.yaml").read_text(encoding="utf-8") == original
    assert not (project / ".agents").exists()
    assert not (project / ".codex").exists()
