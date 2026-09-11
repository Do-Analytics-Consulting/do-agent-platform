from __future__ import annotations

import importlib.util
import shutil
import tomllib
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
    assert databricks["readiness"] == "ready"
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
    capabilities_path = project / ".ai/capabilities.yaml"
    capabilities = yaml.safe_load(capabilities_path.read_text(encoding="utf-8"))
    fabric = next(item for item in capabilities["capabilities"] if item["id"] == "microsoft-fabric")
    fabric["agent"] = "database-engineering-agent"
    capabilities_path.write_text(
        yaml.safe_dump(capabilities, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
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
    assert proposal["readiness"] == "ready"
    assert proposal["blockers"] == []


def test_discover_reports_blockers_for_capability_with_planned_agent(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "database-project"
    (project / "migrations").mkdir(parents=True)
    (project / "migrations/001_init.sql").write_text("CREATE TABLE clientes (id int);\n", encoding="utf-8")

    result = runtime.discover_project(platform, project)

    proposal = next(item for item in result["proposals"] if item["capability_id"] == "database")
    assert proposal["readiness"] == "planned"
    assert "database-engineering-agent" in proposal["blockers"][0]


def test_compose_blocks_detected_but_planned_capability_without_mutation(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "database-project"
    (project / "migrations").mkdir(parents=True)
    (project / "migrations/001_init.sql").write_text("CREATE TABLE clientes (id int);\n", encoding="utf-8")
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
            capability_ids=["database"],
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


def test_agent_toml_materializes_full_contract_from_instructions_workflow_handoffs() -> None:
    runtime = load_runtime()
    agent_dir = ROOT / "agents/client-delivery/databricks-data-engineering-agent"
    manifest = yaml.safe_load((agent_dir / "manifest.yaml").read_text(encoding="utf-8"))

    rendered = runtime._agent_toml(manifest, agent_dir)
    parsed = tomllib.loads(rendered)

    assert parsed["name"] == "databricks-data-engineering-agent"

    instructions_text = (agent_dir / "instructions.md").read_text(encoding="utf-8").strip()
    workflow_text = (agent_dir / "workflow.md").read_text(encoding="utf-8").strip()
    assert instructions_text in parsed["developer_instructions"]
    assert workflow_text in parsed["developer_instructions"]

    assert parsed["contract"]["required_inputs"] == manifest["required_inputs"]
    assert parsed["contract"]["required_outputs"] == manifest["required_outputs"]
    assert parsed["contract"]["quality_gates"] == manifest["quality_gates"]
    assert parsed["contract"]["human_approval_required"] is True
    assert parsed["contract"]["production_access"] is False

    assert parsed["paths"]["owns"] == manifest["owns_paths"]
    assert parsed["paths"]["read_only"] == manifest["read_only_paths"]
    assert parsed["paths"]["forbidden"] == manifest["forbidden_paths"]

    assert parsed["tools"]["allowed"] == manifest["tools"]["allowed"]
    assert parsed["tools"]["denied"] == manifest["tools"]["denied"]

    handoffs = yaml.safe_load((agent_dir / "handoffs.yaml").read_text(encoding="utf-8"))
    rendered_conditions = {route["condition"] for route in parsed["handoff"]}
    source_conditions = {route["condition"] for route in handoffs["routes"]}
    assert rendered_conditions == source_conditions
    assert len(parsed["handoff"]) == len(handoffs["routes"])


def test_agent_toml_falls_back_to_synthesized_text_without_source_files(tmp_path: Path) -> None:
    runtime = load_runtime()
    agent_dir = tmp_path / "legacy-agent"
    agent_dir.mkdir()
    manifest = {
        "id": "legacy-agent",
        "description": "Agente legado sem instructions.md/workflow.md/handoffs.yaml.",
        "objective": "Entregar legado com segurança.",
        "responsibilities": ["Fazer X"],
        "forbidden_responsibilities": ["Acessar PROD"],
        "handoff_targets": {"coordination": "delivery-orchestrator-agent"},
    }

    rendered = runtime._agent_toml(manifest, agent_dir)
    parsed = tomllib.loads(rendered)

    assert "Objetivo: Entregar legado com segurança." in parsed["developer_instructions"]
    assert parsed["contract"]["required_inputs"] == []
    assert parsed["paths"]["owns"] == []
    assert parsed["handoff"] == [{"condition": "coordination", "to": "delivery-orchestrator-agent"}]


def test_compose_materializes_full_contract_for_power_bi(tmp_path: Path) -> None:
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

    runtime.compose_project(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["power-bi"],
    )

    toml_path = project / ".codex/agents/power-bi-semantic-model-agent.toml"
    rendered = toml_path.read_text(encoding="utf-8")
    parsed = tomllib.loads(rendered)

    agent_dir = ROOT / "agents/client-delivery/power-bi-semantic-model-agent"
    instructions_text = (agent_dir / "instructions.md").read_text(encoding="utf-8").strip()
    assert instructions_text in parsed["developer_instructions"]
    assert parsed["contract"]["human_approval_required"] is True
    assert len(parsed["handoff"]) == 4
