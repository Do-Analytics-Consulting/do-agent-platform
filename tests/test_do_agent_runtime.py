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


def test_launcher_uses_all_cached_platform_dependencies_only() -> None:
    launcher = (ROOT / "plugins/do-agent/runtime/do-agent.ps1").read_text(encoding="utf-8")
    runtime = RUNTIME_PATH.read_text(encoding="utf-8")
    assert "--offline" in launcher
    assert "--script" in launcher
    assert '$args[0] -eq "setup"' in launcher
    assert 'dependencies = ["PyYAML>=6.0,<7", "jsonschema>=4.23,<5"]' in runtime


def test_launcher_routes_readiness_before_requiring_uv() -> None:
    launcher = (ROOT / "plugins/do-agent/runtime/do-agent.ps1").read_text(encoding="utf-8")
    assert 'Join-Path $PSScriptRoot "machine-readiness.ps1"' in launcher
    assert '$args[0] -eq "readiness"' in launcher
    assert launcher.index('$args[0] -eq "readiness"') < launcher.index("Get-Command uv")


def snapshot(tmp_path: Path):
    runtime = load_runtime()
    platform = tmp_path / "platform"
    shutil.copytree(ROOT / "templates", platform / "templates")
    shutil.copytree(ROOT / "scripts", platform / "scripts")
    shutil.copytree(ROOT / "contracts", platform / "contracts")
    shutil.copytree(ROOT / "mcp", platform / "mcp")
    shutil.copytree(ROOT / "agents", platform / "agents")
    shutil.copytree(
        ROOT / "skills", platform / "skills", ignore=shutil.ignore_patterns("node_modules", "__pycache__")
    )
    shutil.copytree(ROOT / "adapters", platform / "adapters")
    shutil.copy2(ROOT / "catalog.yaml", platform / "catalog.yaml")
    return runtime.PlatformSnapshot(
        path=platform,
        repository="https://github.com/Do-Analytics-Consulting/do-agent-platform.git",
        ref="main",
        commit="abc123",
    )


def cli_snapshot(tmp_path: Path):
    runtime = load_runtime()
    platform = tmp_path / "platform"
    (platform / "adapters").mkdir(parents=True)
    shutil.copy2(ROOT / "adapters/power-bi-cli.yaml", platform / "adapters/power-bi-cli.yaml")
    return runtime.PlatformSnapshot(platform, "https://github.com/example/platform", "main", "abc123")


def test_project_qa_is_proposed_without_activating_or_inheriting_domains(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "qa-project"
    project.mkdir()
    ordinary_plan = runtime.plan_project_intent(platform, "Aplicação Python.", project)
    assert "project-qa" not in {item["capability_id"] for item in ordinary_plan["proposals"]}
    (project / "qa-plan.md").write_text("QA transversal do projeto autorizado.\n", encoding="utf-8")
    (project / "report.pbip").write_text("{}", encoding="utf-8")
    (project / ".env").write_text("SYNTHETIC_SETTING=preserve\n", encoding="utf-8")

    plan = runtime.plan_project_intent(platform, "Executar QA de projetos.", project)
    assert next(item for item in plan["proposals"] if item["capability_id"] == "project-qa")["readiness"] == "ready"
    discovered = runtime.discover_project(platform, project)
    assert {item["capability_id"] for item in discovered["proposals"]} >= {"project-qa", "power-bi"}
    assert not (project / ".ai").exists()

    runtime.bootstrap_project(
        platform, project=project, mode="adopt", client_id="acme", display_name="ACME",
        environment="dev", confirmed_client="acme", intent="Executar QA transversal.",
    )
    before = (project / ".ai/capabilities.yaml").read_text(encoding="utf-8")
    original_permissions = (project / ".ai/permissions.yaml").read_bytes()
    assert {item["id"] for item in yaml.safe_load(before)["capabilities"]} == {"token-efficiency", "brand"}
    assert not (project / ".codex/agents/qa-automation-agent.toml").exists()

    for confirmed_client, capability_ids, error in [
        ("wrong-client", ["project-qa"], "cliente"), ("acme", [], "confirme"),
    ]:
        with pytest.raises(runtime.DoAgentError, match=error):
            runtime.compose_project(
                platform, project=project, confirmed_client=confirmed_client,
                environment="dev", capability_ids=capability_ids,
            )
        assert (project / ".ai/capabilities.yaml").read_text(encoding="utf-8") == before

    runtime.compose_project(
        platform, project=project, confirmed_client="acme", environment="dev", capability_ids=["project-qa"],
    )
    resolved = runtime.resolve_context(
        platform, project=project, confirmed_client="acme", environment="dev",
        capability_ids=["project-qa"], task="Executar QA transversal do projeto.",
    )
    assert resolved["agents"] == ["qa-automation-agent"]
    assert "do-project-qa" in resolved["skills"]
    assert "frontend-testing" not in resolved["skills"]
    assert set(resolved["mcp_servers"]) <= {"github"}
    assert [item["id"] for item in resolved["capabilities"]] == ["project-qa"]
    configured = yaml.safe_load((project / ".ai/capabilities.yaml").read_text(encoding="utf-8"))
    assert {item["id"] for item in configured["capabilities"]} == {"token-efficiency", "brand", "project-qa"}
    assert not (project / ".codex/agents/power-bi-semantic-model-agent.toml").exists()
    assert (project / ".ai/permissions.yaml").read_bytes() == original_permissions
    assert (project / ".env").read_text(encoding="utf-8") == "SYNTHETIC_SETTING=preserve\n"
    agent = tomllib.loads((project / ".codex/agents/qa-automation-agent.toml").read_text(encoding="utf-8"))
    assert (ROOT / "agents/platform-operations/qa-automation-agent/instructions.md").read_text(
        encoding="utf-8"
    ).strip() in agent["developer_instructions"]
    source_skill = ROOT / "skills/shared/do-project-qa"
    target_skill = project / ".agents/skills/do-project-qa"
    assert (target_skill / "SKILL.md").is_file()
    references = list((source_skill / "references").rglob("*.md"))
    assert references
    for reference in references:
        assert (target_skill / reference.relative_to(source_skill)).read_bytes() == reference.read_bytes()


@pytest.mark.parametrize("blocked_component", ["agent", "skill"])
def test_project_qa_planned_component_blocks_composition_without_mutation(
    tmp_path: Path, blocked_component: str,
) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    catalog_path = platform.path / "catalog.yaml"
    catalog = yaml.safe_load(catalog_path.read_text(encoding="utf-8"))
    group, component_id = (
        ("agents", "qa-automation-agent") if blocked_component == "agent" else ("skills", "do-project-qa")
    )
    next(item for item in catalog[group] if item["id"] == component_id)["status"] = "planned"
    catalog_path.write_text(yaml.safe_dump(catalog, sort_keys=False, allow_unicode=True), encoding="utf-8")
    project = tmp_path / "qa-project"
    runtime.bootstrap_project(
        platform, project=project, mode="init", client_id="acme", display_name="ACME",
        environment="dev", confirmed_client="acme", intent="Executar QA transversal.",
    )
    original = (project / ".ai/capabilities.yaml").read_bytes()
    with pytest.raises(runtime.DoAgentError, match="planned|blocked"):
        runtime.compose_project(
            platform, project=project, confirmed_client="acme", environment="dev", capability_ids=["project-qa"],
        )
    assert (project / ".ai/capabilities.yaml").read_bytes() == original
    assert not (project / ".codex/agents/qa-automation-agent.toml").exists()
    assert not (project / ".agents/skills/do-project-qa").exists()


def test_project_qa_rejects_production_and_preserves_conflicting_skill(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "qa-project"
    runtime.bootstrap_project(
        platform, project=project, mode="init", client_id="acme", display_name="ACME",
        environment="dev", confirmed_client="acme", intent="Executar QA transversal.",
    )
    original = (project / ".ai/capabilities.yaml").read_bytes()
    with pytest.raises(runtime.DoAgentError):
        runtime.compose_project(
            platform, project=project, confirmed_client="acme", environment="prod", capability_ids=["project-qa"],
        )
    target = project / ".agents/skills/do-project-qa/SKILL.md"
    target.parent.mkdir(parents=True)
    target.write_text("conteúdo local que deve ser preservado", encoding="utf-8")
    with pytest.raises(runtime.DoAgentError, match="conflitante"):
        runtime.compose_project(
            platform, project=project, confirmed_client="acme", environment="dev", capability_ids=["project-qa"],
        )
    assert (project / ".ai/capabilities.yaml").read_bytes() == original
    assert target.read_text(encoding="utf-8") == "conteúdo local que deve ser preservado"
    assert not (project / ".codex/agents/qa-automation-agent.toml").exists()


def test_init_creates_governed_project_from_platform_snapshot(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "new-project"
    platform = snapshot(tmp_path)

    result = runtime.bootstrap_project(
        platform,
        project=project,
        mode="init",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
        owner="acme-analytics",
    )

    project_config = yaml.safe_load((project / ".ai/project.yaml").read_text(encoding="utf-8"))
    platform_config = yaml.safe_load((project / ".ai/agent-platform.yaml").read_text(encoding="utf-8"))
    assert project_config["client_id"] == "acme"
    assert project_config["display_name"] == "ACME"
    assert project_config["owner"] == "acme-analytics"
    assert project_config["environment"] == "dev"
    assert platform_config["repository"].startswith("https://github.com/")
    assert platform_config["ref"] == "main"
    assert platform_config["commit"] == "abc123"
    assert platform_config["version"] == yaml.safe_load(
        (platform.path / "catalog.yaml").read_text(encoding="utf-8")
    )["version"]
    assert (project / "AGENTS.md").is_file()
    assert (project / ".agents/skills/do-spec-driven/SKILL.md").is_file()
    assert (project / ".agents/skills/do-brand/SKILL.md").is_file()
    agent_path = project / ".codex/agents/delivery-orchestrator-agent.toml"
    assert agent_path.is_file()
    assert set(tomllib.loads(agent_path.read_text(encoding="utf-8"))) == {
        "name",
        "description",
        "developer_instructions",
    }
    assert result["resolved"]["capabilities"] == ["token-efficiency", "brand"]
    assert ".ai/resolved-context.yaml" in result["created"]
    capabilities = yaml.safe_load((project / ".ai/capabilities.yaml").read_text(encoding="utf-8"))["capabilities"]
    assert {item["id"] for item in capabilities} == {"token-efficiency", "brand"}
    for agent_id in [
        "power-bi-semantic-model-agent",
        "fabric-data-engineering-agent",
        "databricks-data-engineering-agent",
        "python-application-agent",
    ]:
        assert not (project / ".codex/agents" / f"{agent_id}.toml").exists()


def test_init_cleans_materialized_files_after_late_failure(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runtime = load_runtime()
    project = tmp_path / "new-project"
    platform = snapshot(tmp_path)

    def fail_mcp_details(*args: object) -> None:
        raise runtime.DoAgentError("falha tardia")

    monkeypatch.setattr(runtime, "_mcp_details", fail_mcp_details)

    with pytest.raises(runtime.DoAgentError, match="falha tardia"):
        runtime.bootstrap_project(
            platform,
            project=project,
            mode="init",
            client_id="acme",
            display_name="ACME",
            environment="dev",
            confirmed_client="acme",
            owner="acme-analytics",
        )

    assert list(project.iterdir()) == []


def test_compose_failure_restores_existing_configs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runtime = load_runtime()
    project = tmp_path / "project"
    ai_dir = project / ".ai"
    ai_dir.mkdir(parents=True)
    names = ("capabilities.yaml", "agents.yaml", "mcp-bindings.yaml", "resolved-context.yaml")
    originals = {name: f"original: {name}\n".encode() for name in names}
    for name, content in originals.items():
        (ai_dir / name).write_bytes(content)
    platform = tmp_path / "platform"
    source = platform / "skills" / "sample"
    source.mkdir(parents=True)
    (source / "SKILL.md").write_text("# Sample\n", encoding="utf-8")

    def fail_mcp_details(*args: object) -> None:
        raise runtime.DoAgentError("falha tardia")

    monkeypatch.setattr(runtime, "_mcp_details", fail_mcp_details)
    with pytest.raises(runtime.DoAgentError, match="falha tardia"):
        runtime._materialize_selection(
            runtime.PlatformSnapshot(platform, "https://github.com/example/platform", "main", "abc123"),
            project=project,
            confirmation={"client_id": "acme", "environment": "dev"},
            capability_data={"capabilities": []},
            agents_data={"enabled": []},
            mcp_data={"bindings": []},
            catalog_agents={},
            catalog_skills={"sample": {"path": "skills/sample"}},
            capability_ids=[],
            agent_ids=[],
            skill_ids=["sample"],
            mcp_ids=[],
        )

    assert {name: (ai_dir / name).read_bytes() for name in names} == originals
    assert not (project / ".agents").exists()


@pytest.mark.parametrize("owner", ["", "replace-me", "client-project"])
def test_bootstrap_rejects_invalid_owner(tmp_path: Path, owner: str) -> None:
    runtime = load_runtime()

    with pytest.raises(runtime.DoAgentError, match="owner explícito e válido"):
        runtime.bootstrap_project(
            snapshot(tmp_path),
            project=tmp_path / "new-project",
            mode="init",
            client_id="acme",
            display_name="ACME",
            environment="dev",
            confirmed_client="acme",
            owner=owner,
        )


def test_init_cli_requires_owner() -> None:
    parser = load_runtime().build_parser()
    base_arguments = [
        "init",
        "--project",
        "C:/temporary-project",
        "--client-id",
        "acme",
        "--display-name",
        "ACME",
        "--environment",
        "dev",
        "--confirm-client",
        "acme",
    ]

    with pytest.raises(SystemExit):
        parser.parse_args(base_arguments)

    parsed = parser.parse_args([*base_arguments, "--owner", "acme-analytics"])
    assert parsed.owner == "acme-analytics"


def test_plan_maps_explicit_intent_without_changing_empty_project(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "new-project"
    project.mkdir()
    platform = snapshot(tmp_path)

    result = runtime.plan_project_intent(
        platform,
        "Projeto Databricks com dados do Google Drive, modelagem de dados completa e visuais.",
        project,
    )

    databricks = next(item for item in result["proposals"] if item["capability_id"] == "databricks")
    database = next(item for item in result["proposals"] if item["capability_id"] == "database")
    assert databricks["readiness"] == "ready"
    assert database["readiness"] == "ready"
    assert {item["id"] for item in result["gaps"]} == {"google-drive-ingestion"}
    assert {item["capability_id"] for item in result["proposals"]} >= {
        "databricks",
        "database",
        "power-bi-report",
    }
    assert list(project.iterdir()) == []

    for intent in ("Modelar pedidos B2B", "Evoluir schema de pedidos"):
        pilot = runtime.plan_project_intent(platform, intent)
        assert {item["capability_id"] for item in pilot["proposals"]} == {"database"}


def test_init_records_explicit_intent_for_later_confirmed_composition(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "new-project"
    platform = snapshot(tmp_path)

    result = runtime.bootstrap_project(
        platform,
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
    assert intent["platform"]["version"] == yaml.safe_load(
        (platform.path / "catalog.yaml").read_text(encoding="utf-8")
    )["version"]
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


def test_bootstrap_rejects_conflicting_active_default_without_leaving_governance_files(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "existing-project"
    (project / ".agents/skills/do-brand").mkdir(parents=True)
    marker = project / ".agents/skills/do-brand/SKILL.md"
    marker.write_text("local content\n", encoding="utf-8")
    (project / "app.py").write_text("print('ok')\n", encoding="utf-8")

    with pytest.raises(runtime.DoAgentError, match="skill local conflitante"):
        runtime.bootstrap_project(
            snapshot(tmp_path),
            project=project,
            mode="adopt",
            client_id="acme",
            display_name="ACME",
            environment="dev",
            confirmed_client="acme",
        )

    assert marker.read_text(encoding="utf-8") == "local content\n"
    assert not (project / ".ai").exists()
    assert not (project / "AGENTS.md").exists()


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
    assert ".ai" in result["created"]
    assert result["preserved"] == ["AGENTS.md"]
    bindings = yaml.safe_load((project / ".ai/mcp-bindings.yaml").read_text(encoding="utf-8"))
    assert bindings["profile"] == "development"
    permissions = yaml.safe_load((project / ".ai/permissions.yaml").read_text(encoding="utf-8"))
    assert permissions["read"] == permissions["write"] == ["**"]
    assert permissions["production_write"] is False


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
    capabilities["capabilities"].append(
        {
            "id": "microsoft-fabric",
            "label": "Microsoft Fabric",
            "status": "active",
            "environments": ["local", "dev", "hml"],
            "agent": "power-automate-agent",
            "skills": [],
            "mcp_servers": [],
            "notes": "Fixture de capability ativa inconsistente.",
        }
    )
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

    with pytest.raises(runtime.DoAgentError, match="não configurada"):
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


def test_discover_ignores_uv_cache(tmp_path: Path) -> None:
    runtime = load_runtime()
    project = tmp_path / "cache-only-project"
    cache = project / ".uv-cache"
    cache.mkdir(parents=True)
    (cache / "report.pbix").write_bytes(b"fake-pbix")
    (cache / "metadata.py").write_text("Databricks Unity Catalog with Power BI DAX and pytest.", encoding="utf-8")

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


def test_discover_reports_database_foundation_ready(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "database-project"
    (project / "migrations").mkdir(parents=True)
    (project / "migrations/001_init.sql").write_text("CREATE TABLE clientes (id int);\n", encoding="utf-8")

    result = runtime.discover_project(platform, project)

    proposal = next(item for item in result["proposals"] if item["capability_id"] == "database")
    assert proposal["readiness"] == "ready"
    assert proposal["blockers"] == []


def test_compose_materializes_all_database_foundation_skills(tmp_path: Path) -> None:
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
    result = runtime.compose_project(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["database"],
    )
    foundation = {path.name for path in (ROOT / "skills/database/foundation").iterdir() if path.is_dir()}
    workloads = {path.name for path in (ROOT / "skills/database/workload").iterdir() if path.is_dir()}
    assert len(foundation) == 16
    assert foundation <= set(result["resolved"]["skills"])
    assert not workloads.intersection(result["resolved"]["skills"])
    assert all((project / ".agents/skills" / skill_id / "SKILL.md").is_file() for skill_id in foundation)
    assert (project / ".codex/agents/database-engineering-agent.toml").is_file()
    assert not (project / ".agents/skills/database-postgresql").exists()
    assert not (project / ".agents/skills/database-sql-server").exists()
    assert result["new_task_required"] is True

    resolved = runtime.resolve_context(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["database"],
        task="Modelagem de dados para pedidos",
    )
    assert foundation <= set(resolved["skills"])


def test_compose_database_workloads_without_foundation_agent_or_engines(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    for intent in ("OLTP", "data warehouse", "lakehouse", "relatórios operacionais"):
        planned = runtime.plan_project_intent(platform, intent)
        assert "database-workloads" in {item["capability_id"] for item in planned["proposals"]}
        if intent == "lakehouse":
            assert {item["capability_id"] for item in planned["proposals"]} == {"database-workloads"}
    project = tmp_path / "workload-project"
    project.mkdir()
    (project / "README.md").write_text("Sistema OLTP com relatórios operacionais.\n", encoding="utf-8")

    proposal = next(
        item for item in runtime.discover_project(platform, project)["proposals"]
        if item["capability_id"] == "database-workloads"
    )
    assert proposal["readiness"] == "ready"
    runtime.bootstrap_project(
        platform,
        project=project,
        mode="adopt",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
    )
    assert not (project / ".agents/skills/oltp-modeling").exists()

    result = runtime.compose_project(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["database-workloads"],
    )
    workloads = {path.name for path in (ROOT / "skills/database/workload").iterdir() if path.is_dir()}
    assert len(workloads) == 4
    assert workloads <= set(result["resolved"]["skills"])
    assert all((project / ".agents/skills" / skill_id / "SKILL.md").is_file() for skill_id in workloads)
    assert (project / ".codex/agents/database-workloads-agent.toml").is_file()
    assert not (project / ".codex/agents/database-engineering-agent.toml").exists()
    assert not (project / ".agents/skills/database-postgresql").exists()
    assert result["resolved"]["mcp_servers"] == []
    assert result["new_task_required"] is True

    resolved = runtime.resolve_context(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["database-workloads"],
        task="Revisar OLTP, data warehouse, lakehouse e relatórios operacionais",
    )
    assert workloads <= set(resolved["skills"])
    with pytest.raises(runtime.DoAgentError, match="microsoft-fabric"):
        runtime.resolve_context(
            platform,
            project=project,
            confirmed_client="acme",
            environment="dev",
            capability_ids=["database-workloads"],
            task="Configurar Fabric lakehouse",
        )


def test_power_automate_flowagent_composes_from_confirmed_snapshot_only(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "power-automate-project"
    project.mkdir()
    (project / "flow.md").write_text("Power Automate cloud flow\n", encoding="utf-8")
    runtime.bootstrap_project(
        platform,
        project=project,
        mode="adopt",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
    )

    power_automate_skills = {
        "power-automate-architecture", "design-flow-cloud", "design-flow-desktop",
        "automate-ui-desktop", "use-connectors-desktop",
        "diagnose-flow-cloud", "diagnose-flow-desktop", "deliver-power-automate",
    }
    initial = next(
        item for item in runtime.discover_project(platform, project)["proposals"]
        if item["capability_id"] == "power-automate"
    )
    assert initial["readiness"] == "ready"
    snapshot_catalog = runtime._load_yaml(platform.path / "catalog.yaml")
    next(item for item in snapshot_catalog["agents"] if item["id"] == "power-automate-agent")["status"] = "planned"
    for item in snapshot_catalog["skills"]:
        if item["id"] in power_automate_skills:
            item["status"] = "planned"
    runtime._write_yaml(platform.path / "catalog.yaml", snapshot_catalog)

    proposal = next(
        item for item in runtime.discover_project(platform, project)["proposals"]
        if item["capability_id"] == "power-automate"
    )
    assert proposal["readiness"] == "planned"
    with pytest.raises(runtime.DoAgentError, match="detectada, mas ainda planned"):
        runtime.compose_project(
            platform, project=project, confirmed_client="acme", environment="dev",
            capability_ids=["power-automate"],
        )

    next(item for item in snapshot_catalog["agents"] if item["id"] == "power-automate-agent")["status"] = "active"
    runtime._write_yaml(platform.path / "catalog.yaml", snapshot_catalog)
    proposal = next(
        item for item in runtime.discover_project(platform, project)["proposals"]
        if item["capability_id"] == "power-automate"
    )
    assert proposal["readiness"] == "blocked"
    assert any("diagnose-flow-cloud" in blocker for blocker in proposal["blockers"])
    for item in snapshot_catalog["skills"]:
        if item["id"] in power_automate_skills:
            item["status"] = "active"
    runtime._write_yaml(platform.path / "catalog.yaml", snapshot_catalog)
    snapshot_registry = runtime._load_yaml(platform.path / "mcp/registry.yaml")
    next(item for item in snapshot_registry["servers"] if item["id"] == "flowagent")["status"] = "active"
    runtime._write_yaml(platform.path / "mcp/registry.yaml", snapshot_registry)

    runtime.compose_project(
        platform, project=project, confirmed_client="acme", environment="dev",
        capability_ids=["power-automate"],
    )
    capability = next(
        item for item in runtime._load_yaml(project / ".ai/capabilities.yaml")["capabilities"]
        if item["id"] == "power-automate"
    )
    assert capability["mcp_servers"] == ["flowagent", "power-automate-desktop-authoring"]
    assert power_automate_skills <= set(capability["skills"])
    for skill_id in power_automate_skills:
        assert (project / ".agents/skills" / skill_id / "SKILL.md").is_file()

    codex_home = tmp_path / "codex-home"
    monkeypatch.setattr(runtime.Path, "home", lambda: codex_home)
    resolved = runtime.resolve_context(
        platform, project=project, confirmed_client="acme", environment="dev",
        capability_ids=["power-automate"], task="Revisar o Power Automate cloud flow",
    )
    assert resolved["mcp_details"][0]["state"] == "needs-install"
    (codex_home / ".codex").mkdir(parents=True)
    (codex_home / ".codex/config.toml").write_text(
        '[mcp_servers.flowagent]\ncommand = "node"\nargs = ["placeholder"]\n', encoding="utf-8"
    )
    resolved = runtime.resolve_context(
        platform, project=project, confirmed_client="acme", environment="dev",
        capability_ids=["power-automate"], task="Revisar o Power Automate cloud flow",
    )
    assert resolved["mcp_servers"] == ["flowagent", "power-automate-desktop-authoring"]
    assert power_automate_skills <= set(resolved["skills"])
    assert resolved["mcp_details"][0]["state"] == "ready"
    assert resolved["mcp_details"][0]["preparation"]["mode"] == "marketplace-plugin"
    assert resolved["mcp_details"][1]["state"] == "needs-install"
    assert resolved["mcp_details"][1]["preparation"]["mode"] == "manual-local"


def test_power_automate_desktop_intent_and_project_are_detected(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "pad-project"
    project.mkdir()
    (project / "bot.md").write_text("Fluxo PAD com ações Robin", encoding="utf-8")

    intent = runtime.plan_project_intent(platform, "Diagnosticar um fluxo PAD")
    assert any(item["capability_id"] == "power-automate" for item in intent["proposals"])
    discovered = runtime.discover_project(platform, project)
    assert any(item["capability_id"] == "power-automate" for item in discovered["proposals"])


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
    assert {item["id"] for item in capabilities["capabilities"]} == {
        "token-efficiency",
        "brand",
        "power-bi",
    }
    assert power_bi["status"] == "active"
    assert "power-bi-tmdl-standard" in power_bi["skills"]
    assert power_bi["mcp_servers"] == ["power-bi-local"]
    assert (project / ".agents/skills/power-bi-modeling/SKILL.md").is_file()
    model_cli_skills = {"dax", "deployment", "diagnostics", "docs", "modeling", "partitions", "security"}
    assert all((project / f".agents/skills/pbi-cli-{topic}/SKILL.md").is_file() for topic in model_cli_skills)
    assert not (project / ".agents/skills/pbi-cli-visuals").exists()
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

    with pytest.raises(runtime.DoAgentError, match="power-bi-report"):
        runtime.resolve_context(
            platform,
            project=project,
            confirmed_client="acme",
            environment="dev",
            capability_ids=["power-bi"],
            task="Criar páginas, visuais e tema PBIR para o dashboard executivo",
        )


def test_compose_materializes_power_bi_report_context_from_intent(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "power-bi-report-project"
    runtime.bootstrap_project(
        platform,
        project=project,
        mode="init",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
        intent="Criar um dashboard Power BI PBIR com páginas, visuais e tema.",
    )

    runtime.compose_project(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["power-bi-report"],
    )

    capabilities = yaml.safe_load((project / ".ai/capabilities.yaml").read_text(encoding="utf-8"))
    report = next(item for item in capabilities["capabilities"] if item["id"] == "power-bi-report")
    assert report["status"] == "active"
    assert report["mcp_servers"] == ["power-bi-report-local", "power-bi-local"]
    assert (project / ".agents/skills/powerbi-report-authoring/SKILL.md").is_file()
    report_cli_skills = {"custom-visuals", "filters", "pages", "report", "themes", "visuals"}
    assert all((project / f".agents/skills/pbi-cli-{topic}/SKILL.md").is_file() for topic in report_cli_skills)
    assert not (project / ".agents/skills/pbi-cli-partitions").exists()
    assert (project / ".codex/agents/power-bi-report-agent.toml").is_file()

    resolved = runtime.resolve_context(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["power-bi-report"],
        task="Criar páginas, visuais e tema PBIR para o dashboard executivo",
    )
    assert resolved["agents"] == ["power-bi-report-agent"]
    assert resolved["mcp_servers"] == ["power-bi-report-local", "power-bi-local"]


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
    assert not (project / ".agents/skills/power-bi-modeling").exists()
    assert not (project / ".codex/agents/power-bi-semantic-model-agent.toml").exists()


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

    assert set(parsed) == {"name", "description", "developer_instructions"}
    contract_text = parsed["developer_instructions"]
    assert "## Contrato operacional" in contract_text
    assert "human_approval_required: true" in contract_text
    assert "production_access: false" in contract_text
    assert "consulte .ai/resolved-context.yaml antes de alegar ausência de MCP" in contract_text
    for required_input in manifest["required_inputs"]:
        assert required_input in contract_text
    for owned_path in manifest["owns_paths"]:
        assert owned_path in contract_text
    handoffs = yaml.safe_load((agent_dir / "handoffs.yaml").read_text(encoding="utf-8"))
    for route in handoffs["routes"]:
        assert route["condition"] in contract_text
        assert route["to"] in contract_text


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
    assert set(parsed) == {"name", "description", "developer_instructions"}
    assert "coordination -> delivery-orchestrator-agent" in parsed["developer_instructions"]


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
    assert set(parsed) == {"name", "description", "developer_instructions"}
    assert "human_approval_required: true" in parsed["developer_instructions"]


def test_resolve_includes_redacted_mcp_readiness_details(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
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
    codex_home = tmp_path / "codex-home"
    monkeypatch.setattr(runtime.Path, "home", lambda: codex_home)
    (codex_home / ".codex").mkdir(parents=True)
    (codex_home / ".codex" / "config.toml").write_text(
        '[mcp_servers.powerbi-modeling-mcp]\ncommand = "private-command"\n'
        '[mcp_servers.powerbi-modeling-mcp.env]\nTOKEN = "secret"\n',
        encoding="utf-8",
    )

    resolved = runtime.resolve_context(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=["power-bi"],
        task="Revisar as medidas DAX",
    )

    assert resolved["mcp_servers"] == ["power-bi-local"]
    detail = resolved["mcp_details"][0]
    assert detail["id"] == "power-bi-local"
    assert detail["state"] == "ready"
    assert detail["aliases"] == ["powerbi-modeling-mcp"]
    assert detail["machine_requirements"] == [
        {
            "id": "nodejs",
            "minimum_version": "18",
            "reason": "Necessário para executar o servidor local Power BI Modeling via npx.",
        },
        {
            "id": "npx",
            "reason": "Necessário para preparar e executar o servidor local Power BI Modeling.",
        },
    ]
    assert detail["preparation"]["required_environment_variables"] == []
    rendered = yaml.safe_dump(resolved, sort_keys=False)
    assert "private-command" not in rendered
    assert "secret" not in rendered


def test_mcp_configuration_entries_keep_names_only_and_report_unreadable(tmp_path: Path) -> None:
    runtime = load_runtime()
    json_path = tmp_path / ".mcp.json"
    json_path.write_text(
        '{"mcpServers": {"first": {"env": {"TOKEN": "secret"}}}, '
        '"mcp_servers": {"second": {"env": {"PROFILE": "private"}}, "empty": null}}',
        encoding="utf-8",
    )
    assert runtime._mcp_configuration_entries(json_path) == (
        {"first": {"TOKEN"}, "second": {"PROFILE"}, "empty": set()}, False,
    )

    toml_path = tmp_path / "config.toml"
    toml_path.write_text('[mcp_servers.third.env]\nTOKEN = "secret"\n', encoding="utf-8")
    assert runtime._mcp_configuration_entries(toml_path) == ({"third": {"TOKEN"}}, False)

    json_path.write_text("{invalid", encoding="utf-8")
    assert runtime._mcp_configuration_entries(json_path) == ({}, True)


def test_mcp_details_expose_only_safe_declared_machine_requirements(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "project"
    project.mkdir()
    registry_path = platform.path / "mcp/registry.yaml"
    registry = runtime._load_yaml(registry_path)
    server = next(item for item in registry["servers"] if item["id"] == "power-bi-local")
    server["readiness"]["machine_requirements"].append({
        "id": "nodejs",
        "minimum_version": "18",
        "reason": "Safe reason",
        "command": "private-command",
        "token": "secret",
    })
    runtime._write_yaml(registry_path, registry)
    monkeypatch.setattr(
        runtime,
        "_mcp_configuration_inventory",
        lambda _project: ({"project": {}, "global": {}}, False),
    )

    detail = runtime._mcp_details(platform, project, ["power-bi-local"])[0]

    assert detail["machine_requirements"][-1] == {
        "id": "nodejs",
        "minimum_version": "18",
        "reason": "Safe reason",
    }
    rendered = yaml.safe_dump(detail, sort_keys=False)
    assert "private-command" not in rendered
    assert "secret" not in rendered


def test_mcp_readiness_accepts_only_declared_aliases_and_handles_remote_oauth(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "project"
    project.mkdir()

    monkeypatch.setattr(
        runtime,
        "_mcp_configuration_inventory",
        lambda _project: ({"project": {"powerbi-modeling-mcp-typo": set()}, "global": {}}, False),
    )
    typo_detail = runtime._mcp_details(platform, project, ["power-bi-local"])[0]
    assert typo_detail["state"] == "needs-install"

    monkeypatch.setattr(
        runtime,
        "_mcp_configuration_inventory",
        lambda _project: ({"project": {}, "global": {"fabric-core": set()}}, False),
    )
    monkeypatch.setenv("FABRIC_CORE_MCP_URL", "https://private.example.test/mcp")
    fabric_detail = runtime._mcp_details(platform, project, ["fabric-core"])[0]
    assert fabric_detail["state"] == "needs-auth"
    assert fabric_detail["transport"] == "remote"
    assert fabric_detail["preparation"]["mode"] == "remote-oauth"
    assert "kit" not in fabric_detail["preparation"]
    assert "private.example.test" not in yaml.safe_dump(fabric_detail)


def test_mcp_readiness_marks_unreadable_configuration_unverified(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "project"
    project.mkdir()
    monkeypatch.setattr(
        runtime,
        "_mcp_configuration_inventory",
        lambda _project: ({"project": {}, "global": {}}, True),
    )

    detail = runtime._mcp_details(platform, project, ["databricks-local"])[0]
    assert detail["state"] == "configured-unverified"


def test_mcp_readiness_uses_real_installer_configuration_by_scope(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "project"
    project.mkdir()
    (project / ".codex").mkdir()
    (project / ".codex" / "config.toml").write_text(
        '[mcp_servers.databricks]\ncommand = "uv"\nargs = ["run", "server.py"]\n'
        '[mcp_servers.databricks.env]\nDATABRICKS_CONFIG_PROFILE = "acme-dev"\n',
        encoding="utf-8",
    )
    codex_home = tmp_path / "codex-home"
    monkeypatch.setattr(runtime.Path, "home", lambda: codex_home)
    (codex_home / ".codex").mkdir(parents=True)
    (codex_home / ".codex" / "config.toml").write_text(
        '[mcp_servers.fabric-local]\ncommand = "npx"\n'
        '[mcp_servers.powerbi-modeling-mcp]\ncommand = "npx"\n'
        '[mcp_servers.powerbi-report]\ncommand = "npx"\n',
        encoding="utf-8",
    )

    details = runtime._mcp_details(platform, project, [
        "databricks-local", "fabric-local", "power-bi-local", "power-bi-report-local",
    ])

    assert {detail["id"]: detail["state"] for detail in details} == {
        "databricks-local": "configured-unverified",
        "fabric-local": "ready",
        "power-bi-local": "ready",
        "power-bi-report-local": "ready",
    }


def test_install_mcp_returns_a_scoped_plan_without_approval(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "project"
    project.mkdir()
    monkeypatch.setattr(
        runtime,
        "validate_project",
        lambda *_args, **_kwargs: {"capabilities": [{"mcp_servers": ["power-bi-report-local"]}]},
    )

    result = runtime.install_mcp(
        platform, project=project, confirmed_client="acme", environment="dev", server_id="power-bi-report-local"
    )

    assert result["status"] == "approval-required"
    assert result["plan"]["scope"] == "global"
    assert result["plan"]["source"]["commit"] == "1bbb9664aac199575e878fce7364512cf1dd5e55"


def test_install_mcp_requires_matching_approval_and_records_only_metadata(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "project"
    project.mkdir()
    monkeypatch.setattr(
        runtime,
        "validate_project",
        lambda *_args, **_kwargs: {"capabilities": [{"mcp_servers": ["databricks-local"]}]},
    )
    with pytest.raises(runtime.DoAgentError, match="repetir exatamente"):
        runtime.install_mcp(
            platform, project=project, confirmed_client="acme", environment="dev",
            server_id="databricks-local", approved_server_id="fabric-local",
        )

    def fake_fetch(_installation, destination):
        kit = destination / "databricks-mcp"
        kit.mkdir(parents=True)
        (kit / "configurar_databricks.ps1").write_text("# fixture", encoding="utf-8")
        return destination

    calls: list[list[str]] = []
    monkeypatch.setattr(runtime, "_fetch_mcp_kit", fake_fetch)
    monkeypatch.setattr(runtime.shutil, "which", lambda command: "pwsh" if command == "pwsh" else None)
    monkeypatch.setattr(runtime.subprocess, "run", lambda command, **_kwargs: calls.append(command))

    result = runtime.install_mcp(
        platform, project=project, confirmed_client="acme", environment="dev",
        server_id="databricks-local", approved_server_id="databricks-local",
    )

    receipt = yaml.safe_load((project / ".ai/mcp-installations.yaml").read_text(encoding="utf-8"))
    assert result["status"] == "installed"
    assert result["plan"]["scope"] == "project"
    assert calls[0][0] == "pwsh"
    assert calls[0][-2:] == ["-DatabricksProfile", "acme-dev"]
    assert receipt["installations"] == [{
        "server": "databricks-local", "kit": "databricks-mcp", "scope": "project",
        "repository": "https://github.com/Do-Analytics-Consulting/mcp-kits.git",
        "commit": "1bbb9664aac199575e878fce7364512cf1dd5e55",
        "entrypoint": "configurar_databricks.ps1",
    }]


def test_install_mcp_failure_removes_project_kit_without_receipt(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runtime = load_runtime()
    platform_dir = tmp_path / "platform"
    (platform_dir / "mcp").mkdir(parents=True)
    shutil.copy2(ROOT / "mcp/registry.yaml", platform_dir / "mcp/registry.yaml")
    platform = runtime.PlatformSnapshot(platform_dir, "https://github.com/example/platform", "main", "abc123")
    project = tmp_path / "project"
    project.mkdir()
    monkeypatch.setattr(
        runtime,
        "validate_project",
        lambda *_args, **_kwargs: {"capabilities": [{"mcp_servers": ["databricks-local"]}]},
    )

    def fake_fetch(_installation, destination):
        kit = destination / "databricks-mcp"
        kit.mkdir(parents=True)
        (kit / "configurar_databricks.ps1").write_text("# fixture", encoding="utf-8")
        return destination

    def fail_installer(command, **_kwargs):
        raise runtime.subprocess.CalledProcessError(1, command)

    monkeypatch.setattr(runtime, "_fetch_mcp_kit", fake_fetch)
    monkeypatch.setattr(runtime.subprocess, "run", fail_installer)

    with pytest.raises(runtime.DoAgentError, match="instalação do MCP falhou"):
        runtime.install_mcp(
            platform, project=project, confirmed_client="acme", environment="dev",
            server_id="databricks-local", approved_server_id="databricks-local",
        )

    assert not (project / "databricks-mcp").exists()
    assert not (project / ".ai/mcp-installations.yaml").exists()


def test_install_mcp_refreshes_resolved_mcp_details(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "project"
    (project / ".ai").mkdir(parents=True)
    runtime._write_yaml(project / ".ai/resolved-context.yaml", {
        "version": 1,
        "mcp_servers": ["databricks-local"],
        "mcp_details": [{"id": "databricks-local", "state": "needs-install"}],
    })
    monkeypatch.setattr(
        runtime,
        "validate_project",
        lambda *_args, **_kwargs: {"capabilities": [{"mcp_servers": ["databricks-local"]}]},
    )

    def fake_fetch(_installation, destination):
        kit = destination / "databricks-mcp"
        kit.mkdir(parents=True)
        (kit / "configurar_databricks.ps1").write_text("# fixture", encoding="utf-8")
        return destination

    refreshed = [{"id": "databricks-local", "state": "configured-unverified"}]
    monkeypatch.setattr(runtime, "_fetch_mcp_kit", fake_fetch)
    monkeypatch.setattr(runtime, "_mcp_details", lambda *_args: refreshed)
    monkeypatch.setattr(runtime.shutil, "which", lambda _command: "pwsh")
    monkeypatch.setattr(runtime.subprocess, "run", lambda *_args, **_kwargs: None)

    result = runtime.install_mcp(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        server_id="databricks-local",
        approved_server_id="databricks-local",
    )

    assert result["mcp_details"] == refreshed
    context = runtime._load_yaml(project / ".ai/resolved-context.yaml")
    assert context["mcp_details"] == refreshed


def test_cli_discovery_reports_installed_versions_without_mutation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    runtime = load_runtime()
    platform = cli_snapshot(tmp_path)
    monkeypatch.setattr(runtime.shutil, "which", lambda name: f"C:/tools/{name}.exe")

    def version(command, **_kwargs):
        value = "pbi-cli, version 3.12.0" if "pbi.exe" in command[0] else "1.0.0"
        return runtime.subprocess.CompletedProcess(command, 0, value, "")

    monkeypatch.setattr(runtime.subprocess, "run", version)
    details = runtime._cli_details(platform, ["power-bi-report"])
    assert [(item["id"], item["state"]) for item in details] == [
        ("pbi-cli", "ready"), ("powerbi-desktop-bridge", "ready"),
    ]
    assert len(runtime._cli_details(platform, ["power-bi"])) == 1


def test_cli_discovery_accepts_older_snapshot_without_catalog(tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = runtime.PlatformSnapshot(tmp_path, "https://github.com/example/platform", "main", "abc123")
    assert runtime._cli_details(platform, ["power-bi"]) == []
    with pytest.raises(runtime.DoAgentError, match="não instalável"):
        runtime._cli_installation_plan(platform, "pbi-cli")


def test_cli_discovery_distinguishes_missing_and_wrong_version(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    runtime = load_runtime()
    platform = cli_snapshot(tmp_path)
    monkeypatch.setattr(runtime.shutil, "which", lambda name: None if name == "pbi" else "bridge.exe")
    monkeypatch.setattr(runtime.subprocess, "run", lambda command, **_kwargs: (
        runtime.subprocess.CompletedProcess(command, 0, "0.9.0", "")
    ))
    details = runtime._cli_details(platform, ["power-bi-report"])
    assert [item["state"] for item in details] == ["needs-install", "unsupported-version"]


def test_cli_install_requires_capability_and_exact_approval(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    runtime = load_runtime()
    platform = cli_snapshot(tmp_path)
    project = tmp_path / "project"
    project.mkdir()
    monkeypatch.setattr(runtime, "validate_project", lambda *_args, **_kwargs: {
        "capabilities": [{"id": "power-bi-report", "status": "active"}],
    })
    plan = runtime.install_cli(
        platform, project=project, confirmed_client="acme", environment="dev", tool_id="pbi-cli",
    )
    assert plan["status"] == "approval-required"
    assert plan["plan"]["registry"] == "https://pypi.org/simple"
    assert not (project / ".ai").exists()
    with pytest.raises(runtime.DoAgentError, match="repetir exatamente"):
        runtime.install_cli(
            platform, project=project, confirmed_client="acme", environment="dev",
            tool_id="pbi-cli", approved_tool_id="powerbi-desktop-bridge",
        )
    monkeypatch.setattr(runtime, "validate_project", lambda *_args, **_kwargs: {"capabilities": []})
    with pytest.raises(runtime.DoAgentError, match="não habilitada"):
        runtime.install_cli(
            platform, project=project, confirmed_client="acme", environment="dev", tool_id="pbi-cli",
        )


@pytest.mark.parametrize("tool_id,manager,registry", [
    ("pbi-cli", "uv", "https://pypi.org/simple"),
    ("powerbi-desktop-bridge", "npm", "https://registry.npmjs.org"),
])
def test_cli_install_uses_only_pinned_official_registry_and_refreshes_context(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, tool_id: str, manager: str, registry: str,
) -> None:
    runtime = load_runtime()
    platform = cli_snapshot(tmp_path)
    project = tmp_path / "project"
    (project / ".ai").mkdir(parents=True)
    runtime._write_yaml(project / ".ai/resolved-context.yaml", {
        "version": 1, "capabilities": ["power-bi-report"],
    })
    monkeypatch.setattr(runtime, "validate_project", lambda *_args, **_kwargs: {
        "capabilities": [{"id": "power-bi-report", "status": "active"}],
    })
    calls: list[list[str]] = []
    probes = 0

    def details(_snapshot, _capabilities):
        nonlocal probes
        probes += 1
        return [{"id": tool_id, "state": "needs-install" if probes == 1 else "ready"}]

    monkeypatch.setattr(runtime, "_cli_details", details)
    monkeypatch.setattr(runtime.shutil, "which", lambda command: command if command in {manager, "node"} else None)

    def run(command, **_kwargs):
        if command[0] == "node":
            return runtime.subprocess.CompletedProcess(command, 0, "v20.0.0", "")
        calls.append(command)

    monkeypatch.setattr(runtime.subprocess, "run", run)
    result = runtime.install_cli(
        platform, project=project, confirmed_client="acme", environment="dev",
        tool_id=tool_id, approved_tool_id=tool_id,
    )
    assert result["status"] == "installed"
    assert calls[0][0] == manager
    assert any(registry in part for part in calls[0])
    assert result["cli_details"][0]["state"] == "ready"
    receipt = runtime._load_yaml(project / ".ai/cli-installations.yaml")
    assert receipt["installations"][0]["tool"] == tool_id
    assert receipt["installations"][0]["registry"] == registry


def test_cli_install_failure_does_not_create_receipt(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    runtime = load_runtime()
    platform = cli_snapshot(tmp_path)
    project = tmp_path / "project"
    project.mkdir()
    monkeypatch.setattr(runtime, "validate_project", lambda *_args, **_kwargs: {
        "capabilities": [{"id": "power-bi", "status": "active"}],
    })
    monkeypatch.setattr(runtime, "_cli_details", lambda *_args: [{"id": "pbi-cli", "state": "needs-install"}])
    monkeypatch.setattr(runtime.shutil, "which", lambda _name: "uv")

    def fail(command, **_kwargs):
        raise runtime.subprocess.CalledProcessError(1, command)

    monkeypatch.setattr(runtime.subprocess, "run", fail)
    with pytest.raises(runtime.DoAgentError, match="instalação da CLI.*falhou"):
        runtime.install_cli(
            platform, project=project, confirmed_client="acme", environment="dev",
            tool_id="pbi-cli", approved_tool_id="pbi-cli",
        )
    assert not (project / ".ai/cli-installations.yaml").exists()


@pytest.mark.parametrize("field,value", [
    ("registry", "https://example.com/simple"),
    ("command", "unexpected"),
    ("capabilities", ["power-bi", "power-bi-report", "database"]),
])
def test_cli_install_rejects_tampered_registry(tmp_path: Path, field: str, value: object) -> None:
    runtime = load_runtime()
    platform = cli_snapshot(tmp_path)
    path = platform.path / "adapters/power-bi-cli.yaml"
    data = runtime._load_yaml(path)
    data["tools"][0][field] = value
    runtime._write_yaml(path, data)
    with pytest.raises(runtime.DoAgentError, match="origem ou versão inválida"):
        runtime._cli_installation_plan(platform, "pbi-cli")


def test_cli_discovery_does_not_execute_tampered_command(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    runtime = load_runtime()
    platform = cli_snapshot(tmp_path)
    path = platform.path / "adapters/power-bi-cli.yaml"
    data = runtime._load_yaml(path)
    data["tools"][0]["command"] = "unexpected"
    runtime._write_yaml(path, data)
    monkeypatch.setattr(runtime.shutil, "which", lambda _name: pytest.fail("unexpected probe"))
    with pytest.raises(runtime.DoAgentError, match="origem ou versão inválida"):
        runtime._cli_details(platform, ["power-bi"])


def _ci_fixture(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "project"
    (project / ".ai").mkdir(parents=True)
    # A profile lists snapshot-relative sources and project-relative targets.
    profile = platform.path / "ci-profiles/example"
    profile.mkdir(parents=True)
    (profile / "workflow.yml").write_text("name: check\n", encoding="utf-8")
    (profile / "config.yml").write_text("checks: true\n", encoding="utf-8")
    runtime._write_yaml(profile / "manifest.yaml", {
        "id": "example",
        "files": [
            {"source": "workflow.yml", "target": ".github/workflows/check.yml"},
            {"source": "config.yml", "target": "ci/config.yml"},
        ],
    })
    runtime._write_yaml(project / ".ai/permissions.yaml", {
        "default": "deny",
        "read": [".github/workflows/**", "ci/**"],
        "write": [".github/workflows/**", "ci/**"],
        "never_modify": ["**/.env", "**/secrets/**"],
    })
    monkeypatch.setattr(runtime, "validate_project", lambda *_args, **_kwargs: {})
    return runtime, platform, project, profile


def test_ci_plan_apply_preserve_and_conflict_preflight(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runtime, platform, project, _ = _ci_fixture(tmp_path, monkeypatch)
    kwargs = dict(project=project, confirmed_client="acme", environment="dev", profile_id="example")
    plan = runtime.ci_project(platform, **kwargs)
    assert plan["planned"] == [".github/workflows/check.yml", "ci/config.yml"]
    assert plan["created"] == plan["conflicts"] == []
    assert plan["snapshot_commit"] == "abc123"
    assert not (project / "ci/config.yml").exists()

    created = runtime.ci_project(platform, **kwargs, approved_profile_id="example", expected_commit="abc123")
    assert created["created"] == plan["planned"]
    repeated = runtime.ci_project(platform, **kwargs, approved_profile_id="example", expected_commit="abc123")
    assert repeated["preserved"] == plan["planned"]

    (project / "ci/config.yml").write_text("private content", encoding="utf-8")
    (project / ".github/workflows/check.yml").unlink()
    conflict = runtime.ci_project(platform, **kwargs)
    assert conflict["conflicts"] == ["ci/config.yml"]
    assert "private content" not in str(conflict)
    with pytest.raises(runtime.DoAgentError, match="conflitos de CI"):
        runtime.ci_project(platform, **kwargs, approved_profile_id="example", expected_commit="abc123")
    assert not (project / ".github/workflows/check.yml").exists()


def test_ci_permissions_and_approval_are_fail_closed(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runtime, platform, project, _ = _ci_fixture(tmp_path, monkeypatch)
    kwargs = dict(project=project, confirmed_client="acme", environment="dev", profile_id="example")
    with pytest.raises(runtime.DoAgentError, match="PROD"):
        runtime.ci_project(platform, **{**kwargs, "environment": "prod"})
    with pytest.raises(runtime.DoAgentError, match="repetir exatamente"):
        runtime.ci_project(platform, **kwargs, approved_profile_id="other")
    with pytest.raises(runtime.DoAgentError, match="expected-commit"):
        runtime.ci_project(platform, **kwargs, approved_profile_id="example", expected_commit="old")
    permissions = project / ".ai/permissions.yaml"
    runtime._write_yaml(permissions, {"default": "deny", "read": ["ci/**"], "write": ["ci/**"]})
    plan = runtime.ci_project(platform, **kwargs)
    assert plan["blocked"][0] == {"target": ".github/workflows/check.yml", "reason": ["read", "write"]}
    assert ".github/workflows/check.yml" not in plan["planned"]
    runtime._write_yaml(permissions, {
        "default": "deny", "read": [".github/**", "ci/**"], "write": ["ci/**"],
    })
    with pytest.raises(runtime.DoAgentError, match="write"):
        runtime.ci_project(platform, **kwargs, approved_profile_id="example", expected_commit="abc123")
    assert not (project / "ci/config.yml").exists()
    runtime._write_yaml(permissions, {
        "default": "deny", "read": [".github/**", "ci/**"], "write": [".github/**", "ci/**"],
        "never_modify": ["ci/**"],
    })
    with pytest.raises(runtime.DoAgentError, match="never_modify"):
        runtime.ci_project(platform, **kwargs, approved_profile_id="example", expected_commit="abc123")
    runtime._write_yaml(permissions, {
        "default": "deny", "read": ["**"], "write": ["**"], "never_access": ["ci/**"],
    })
    with pytest.raises(runtime.DoAgentError, match="never_access"):
        runtime.ci_project(platform, **kwargs, approved_profile_id="example", expected_commit="abc123")


@pytest.mark.parametrize("target", ["../escape.yml", "/absolute.yml", "C:/escape.yml", "ci//bad.yml"])
def test_ci_rejects_unsafe_target(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, target: str) -> None:
    runtime, platform, project, profile = _ci_fixture(tmp_path, monkeypatch)
    runtime._write_yaml(profile / "manifest.yaml", {
        "id": "example", "files": [{"source": "config.yml", "target": target}],
    })
    with pytest.raises(runtime.DoAgentError, match="caminho"):
        runtime.ci_project(
            platform, project=project, confirmed_client="acme", environment="dev", profile_id="example",
            approved_profile_id="example",
            expected_commit="abc123",
        )


def test_ci_rejects_linked_target(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runtime, platform, project, _ = _ci_fixture(tmp_path, monkeypatch)
    outside = tmp_path / "outside"
    outside.mkdir()
    try:
        (project / "ci").symlink_to(outside, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("directory symlinks unavailable")
    with pytest.raises(runtime.DoAgentError, match="link ou junction"):
        runtime.ci_project(
            platform, project=project, confirmed_client="acme", environment="dev", profile_id="example",
            approved_profile_id="example",
            expected_commit="abc123",
        )
    assert list(outside.iterdir()) == []


def test_ci_power_bi_requires_discovery_evidence(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runtime, platform, project, profile = _ci_fixture(tmp_path, monkeypatch)
    power_bi = profile.parent / "power-bi"
    profile.rename(power_bi)
    runtime._write_yaml(power_bi / "manifest.yaml", {
        "id": "power-bi", "files": [{"source": "config.yml", "target": "ci/config.yml"}],
    })
    kwargs = dict(project=project, confirmed_client="acme", environment="dev", profile_id="power-bi")
    with pytest.raises(runtime.DoAgentError, match="evidência Power BI"):
        runtime.ci_project(platform, **kwargs)
    (project / "report.pbip").write_text("{}", encoding="utf-8")
    result = runtime.ci_project(platform, **kwargs)
    assert result["evidence"]
    assert result["evidence"][0]["path"] == "report.pbip"
    assert not (project / "ci/config.yml").exists()


def test_install_global_mcp_keeps_the_kit_in_durable_cache(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / "project"
    project.mkdir()
    cache = tmp_path / "mcp-kits"
    monkeypatch.setattr(
        runtime,
        "validate_project",
        lambda *_args, **_kwargs: {"capabilities": [{"mcp_servers": ["power-bi-report-local"]}]},
    )
    monkeypatch.setattr(runtime, "default_mcp_kits_dir", lambda: cache)

    def fake_fetch(_installation, destination):
        kit = destination / "powerbi_report_mcp"
        kit.mkdir(parents=True)
        (kit / "configurar_powerbi_report_mcp.ps1").write_text("# fixture", encoding="utf-8")
        return destination

    monkeypatch.setattr(runtime, "_fetch_mcp_kit", fake_fetch)
    monkeypatch.setattr(runtime.subprocess, "run", lambda *_args, **_kwargs: None)

    result = runtime.install_mcp(
        platform, project=project, confirmed_client="acme", environment="dev",
        server_id="power-bi-report-local", approved_server_id="power-bi-report-local",
    )

    source = cache / result["plan"]["source"]["commit"] / "powerbi_report_mcp"
    assert source.is_dir()


def test_powershell_command_falls_back_when_pwsh_is_unavailable(monkeypatch: pytest.MonkeyPatch) -> None:
    runtime = load_runtime()
    monkeypatch.setattr(runtime.shutil, "which", lambda _command: None)

    assert runtime._powershell_command() == "powershell"


def test_fetch_mcp_kit_enables_windows_long_paths(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    runtime = load_runtime()
    calls: list[list[str]] = []

    def fake_run_git(arguments, _cwd):
        calls.append(arguments)
        return "1bbb9664aac199575e878fce7364512cf1dd5e55" if arguments[:2] == ["rev-parse", "HEAD"] else ""

    monkeypatch.setattr(runtime, "_run_git", fake_run_git)
    destination = tmp_path / "kit"
    runtime._fetch_mcp_kit({
        "repository": runtime.MCP_KITS_REPOSITORY,
        "commit": "1bbb9664aac199575e878fce7364512cf1dd5e55",
    }, destination)

    assert ["config", "core.longpaths", "true"] in calls


@pytest.mark.parametrize(
    ("capability_id", "evidence_name", "evidence_content", "agent_id", "skill_id"),
    [
        ("power-bi", "report.pbix", b"pbix", "power-bi-semantic-model-agent", "power-bi-modeling"),
        ("microsoft-fabric", "fabric.yml", b"workspace: dev\n", "fabric-data-engineering-agent", "fabric-architecture"),
        (
            "databricks",
            "databricks.yml",
            b"bundle:\n  name: demo\n",
            "databricks-data-engineering-agent",
            "databricks-core",
        ),
        (
            "python",
            "pyproject.toml",
            b"[project]\nname = 'demo'\nrequires-python = '>=3.12'\n",
            "python-application-agent",
            "python-architecture",
        ),
    ],
)
def test_compose_materializes_each_active_analytics_capability(
    tmp_path: Path,
    capability_id: str,
    evidence_name: str,
    evidence_content: bytes,
    agent_id: str,
    skill_id: str,
) -> None:
    runtime = load_runtime()
    platform = snapshot(tmp_path)
    project = tmp_path / f"{capability_id}-project"
    project.mkdir()
    (project / evidence_name).write_bytes(evidence_content)
    runtime.bootstrap_project(
        platform,
        project=project,
        mode="adopt",
        client_id="acme",
        display_name="ACME",
        environment="dev",
        confirmed_client="acme",
    )

    proposal = next(
        item for item in runtime.discover_project(platform, project)["proposals"]
        if item["capability_id"] == capability_id
    )
    assert proposal["readiness"] == "ready"

    result = runtime.compose_project(
        platform,
        project=project,
        confirmed_client="acme",
        environment="dev",
        capability_ids=[capability_id],
    )

    assert result["resolved"]["capabilities"] == [capability_id]
    assert (project / ".agents/skills" / skill_id / "SKILL.md").is_file()
    parsed = tomllib.loads((project / ".codex/agents" / f"{agent_id}.toml").read_text(encoding="utf-8"))
    assert set(parsed) == {"name", "description", "developer_instructions"}


@pytest.fixture(scope="module")
def flask_platform(tmp_path_factory: pytest.TempPathFactory):
    # One platform copy per module; each test restores its catalogue mutations.
    return snapshot(tmp_path_factory.mktemp("flask-platform"))


@pytest.fixture
def flask_candidate(flask_platform):
    path = flask_platform.path / "catalog.yaml"
    original = path.read_bytes()
    data = yaml.safe_load(original)
    flask_skills = [item for item in data["skills"] if item["category"] == "flask"]
    assert len(flask_skills) == 21
    agent = next(item for item in data["agents"] if item["id"] == "flask-backend-agent")
    assert agent["status"] == "planned"
    assert all(item["status"] == "planned" for item in flask_skills)
    # Promote catalogue and manifests coherently only inside this disposable snapshot.
    manifest_paths = [flask_platform.path / item["path"] / "manifest.yaml" for item in [agent, *flask_skills]]
    originals = {manifest_path: manifest_path.read_bytes() for manifest_path in manifest_paths}
    agent["status"] = "experimental"
    for item in flask_skills:
        item["status"] = "experimental"
    try:
        for manifest_path, content in originals.items():
            manifest = yaml.safe_load(content)
            assert manifest["status"] == "planned"
            manifest["status"] = "experimental"
            manifest_path.write_text(yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True), encoding="utf-8")
        path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
        yield flask_platform
    finally:
        path.write_bytes(original)
        for manifest_path, content in originals.items():
            manifest_path.write_bytes(content)


def bootstrap_flask_project(runtime, platform, tmp_path: Path) -> Path:
    project = tmp_path / "flask-project"
    runtime.bootstrap_project(
        platform, project=project, mode="init", client_id="synthetic-flask", display_name="Synthetic Flask",
        environment="dev", confirmed_client="synthetic-flask", intent="Construir aplicação Flask.",
    )
    return project


def flask_project_bytes(project: Path) -> dict[str, bytes]:
    return {path.relative_to(project).as_posix(): path.read_bytes()
            for path in project.rglob("*") if path.is_file()}


def test_flask_candidate_composes_and_resolves_complete_content(flask_candidate, tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = flask_candidate
    project = bootstrap_flask_project(runtime, platform, tmp_path)
    local_config = project / ".codex/config.toml"
    local_config.parent.mkdir(exist_ok=True)
    local_config.write_text('model = "preserve-local-model"\n', encoding="utf-8")
    protected = {name: (project / name).read_bytes() for name in
                 ("AGENTS.md", ".ai/permissions.yaml", ".ai/project.yaml", ".codex/config.toml")}
    result = runtime.compose_project(
        platform, project=project, confirmed_client="synthetic-flask", environment="dev", capability_ids=["flask"],
    )
    resolved = runtime.resolve_context(
        platform, project=project, confirmed_client="synthetic-flask", environment="dev",
        capability_ids=["flask"], task="Validar backend Flask.",
    )
    expected_flask = {path.name for path in (ROOT / "skills/flask").glob("flask-*") if path.is_dir()}
    assert len(expected_flask) == 21
    assert {sid for sid in resolved["skills"] if sid.startswith("flask-")} == expected_flask
    assert {"migration-safety", "do-data-modeling", "do-naming", "python-testing"} <= set(resolved["skills"])
    assert resolved["agents"] == ["flask-backend-agent"]
    assert set(resolved["mcp_servers"]) <= {"github"}
    assert result["new_task_required"] is True
    agent = tomllib.loads((project / ".codex/agents/flask-backend-agent.toml").read_text(encoding="utf-8"))
    assert (ROOT / "agents/application-development/flask-backend-agent/instructions.md").read_text(
        encoding="utf-8"
    ).strip() in agent["developer_instructions"]
    assert "production_access: false" in agent["developer_instructions"]
    catalog = yaml.safe_load((platform.path / "catalog.yaml").read_text(encoding="utf-8"))
    entries = {item["id"]: item for item in catalog["skills"]}
    for sid in resolved["skills"]:
        source = platform.path / entries[sid]["path"]
        target = project / ".agents/skills" / sid
        source_files = {path.relative_to(source): path.read_bytes() for path in source.rglob("*") if path.is_file()}
        target_files = {path.relative_to(target): path.read_bytes() for path in target.rglob("*") if path.is_file()}
        assert target_files == source_files
        assert (target / "agents/openai.yaml").is_file()
    assert list((project / ".agents/skills/python-testing/references").glob("*.md"))
    for name, original in protected.items():
        assert (project / name).read_bytes() == original
    before = flask_project_bytes(project)
    repeated = runtime.compose_project(
        platform, project=project, confirmed_client="synthetic-flask", environment="dev", capability_ids=["flask"],
    )
    assert ".agents/skills/flask-templates" in repeated["preserved"]
    assert flask_project_bytes(project) == before


@pytest.mark.parametrize("component", ["agent", "skill"])
def test_flask_planned_component_blocks_without_mutation(flask_candidate, tmp_path: Path, component: str) -> None:
    runtime = load_runtime()
    platform = flask_candidate
    path = platform.path / "catalog.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    group, sid = ("agents", "flask-backend-agent") if component == "agent" else ("skills", "flask-templates")
    next(item for item in data[group] if item["id"] == sid)["status"] = "planned"
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
    project = bootstrap_flask_project(runtime, platform, tmp_path)
    before = flask_project_bytes(project)
    proposals = runtime.discover_project(platform, project)["proposals"]
    # Intent is sufficient when the project has no application files yet.
    intent = runtime.plan_project_intent(platform, "Construir aplicação Flask.", project)
    assert next(item for item in intent["proposals"] if item["capability_id"] == "flask")["readiness"] in {
        "planned", "blocked",
    }
    assert not any(item["capability_id"] == "flask" and item["readiness"] == "ready" for item in proposals)
    with pytest.raises(runtime.DoAgentError, match="planned|blocked"):
        runtime.compose_project(
            platform, project=project, confirmed_client="synthetic-flask", environment="dev", capability_ids=["flask"],
        )
    assert flask_project_bytes(project) == before


def test_flask_missing_transitive_dependency_blocks_composition(flask_candidate, tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = flask_candidate
    path = platform.path / "catalog.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    agent = next(item for item in data["agents"] if item["id"] == "flask-backend-agent")
    assert "migration-safety" in agent["dependencies"] and "do-data-modeling" not in agent["dependencies"]
    data["skills"] = [item for item in data["skills"] if item["id"] != "do-data-modeling"]
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
    project = bootstrap_flask_project(runtime, platform, tmp_path)
    before = flask_project_bytes(project)
    with pytest.raises(runtime.DoAgentError, match="do-data-modeling"):
        runtime.compose_project(
            platform, project=project, confirmed_client="synthetic-flask", environment="dev", capability_ids=["flask"],
        )
    assert flask_project_bytes(project) == before


def test_flask_resolve_rejects_unavailable_transitive_dependency(flask_candidate, tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = flask_candidate
    project = bootstrap_flask_project(runtime, platform, tmp_path)
    runtime.compose_project(
        platform, project=project, confirmed_client="synthetic-flask", environment="dev", capability_ids=["flask"],
    )
    path = platform.path / "catalog.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    next(item for item in data["skills"] if item["id"] == "do-data-modeling")["status"] = "planned"
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
    before = flask_project_bytes(project)
    with pytest.raises(runtime.DoAgentError):
        runtime.resolve_context(
            platform, project=project, confirmed_client="synthetic-flask", environment="dev",
            capability_ids=["flask"], task="Validar backend Flask.",
        )
    assert flask_project_bytes(project) == before


def test_flask_conflicting_skill_and_production_preserve_project(flask_candidate, tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = flask_candidate
    project = bootstrap_flask_project(runtime, platform, tmp_path)
    before = flask_project_bytes(project)
    with pytest.raises(runtime.DoAgentError):
        runtime.compose_project(
            platform, project=project, confirmed_client="synthetic-flask", environment="prod", capability_ids=["flask"],
        )
    assert flask_project_bytes(project) == before
    target = project / ".agents/skills/flask-templates/SKILL.md"
    target.parent.mkdir(parents=True)
    target.write_text("Local divergent content must survive.\n", encoding="utf-8")
    before = flask_project_bytes(project)
    with pytest.raises(runtime.DoAgentError, match="conflitante"):
        runtime.compose_project(
            platform, project=project, confirmed_client="synthetic-flask", environment="dev", capability_ids=["flask"],
        )
    assert flask_project_bytes(project) == before


def test_flask_handoff_example_is_schema_valid_and_synthetic() -> None:
    import json

    from jsonschema import validate

    agent_dir = ROOT / "agents/application-development/flask-backend-agent"
    example = yaml.safe_load((agent_dir / "examples/handoff-synthetic.yaml").read_text(encoding="utf-8"))
    schema = json.loads((ROOT / "contracts/handoff.schema.json").read_text(encoding="utf-8"))
    validate(example, schema)
    assert example["context"]["client_id"] == "synthetic-test-only"
    assert example["context"]["environment"] == "local"
    assert example["status"] == "pending"
    assert "fixture" in example["reason"]["description"]
    agents = {item["id"] for item in yaml.safe_load((ROOT / "catalog.yaml").read_text(encoding="utf-8"))["agents"]}
    assert example["handoff"]["from"] in agents and example["handoff"]["to"] in agents



def test_flask_transitive_cycle_blocks_before_project_mutation(flask_candidate, tmp_path: Path) -> None:
    runtime = load_runtime()
    platform = flask_candidate
    path = platform.path / "catalog.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    next(item for item in data["skills"] if item["id"] == "do-naming")["dependencies"] = ["migration-safety"]
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
    project = bootstrap_flask_project(runtime, platform, tmp_path)
    before = flask_project_bytes(project)
    with pytest.raises(runtime.DoAgentError, match="ciclo"):
        runtime.compose_project(
            platform, project=project, confirmed_client="synthetic-flask", environment="dev", capability_ids=["flask"],
        )
    assert flask_project_bytes(project) == before


@pytest.mark.parametrize("dependency_status", ["planned", "experimental"])
def test_flask_regression_bootstrap_defaults_require_active_transitives(
    flask_candidate, tmp_path: Path, dependency_status: str,
) -> None:
    runtime = load_runtime()
    platform = flask_candidate
    path = platform.path / "catalog.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    skills = {item["id"]: item for item in data["skills"]}
    # Synthetic edge tests defaults' active-only policy independently of Flask candidacy.
    skills["do-context-retrieval"]["dependencies"] = ["do-observability"]
    skills["do-observability"]["status"] = dependency_status
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
    project = tmp_path / "default-project"
    with pytest.raises(runtime.DoAgentError, match="do-observability"):
        runtime.bootstrap_project(
            platform, project=project, mode="init", client_id="synthetic-flask", display_name="Synthetic Flask",
            environment="dev", confirmed_client="synthetic-flask",
        )
    assert not (project / ".ai").exists()
    assert not (project / ".agents").exists()
    assert not (project / "AGENTS.md").exists()
