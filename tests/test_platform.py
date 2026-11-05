from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any
from xml.etree import ElementTree

import yaml

from scripts import check_links
from scripts.generate_report import build_report
from scripts.scaffold_platform import DEFAULT_CLIENT_MCP_PROFILE
from scripts.validate_all import find_cycles, validate
from scripts.validate_paths import actor_from_branch, changed_files, is_allowed, resolve_actor
from scripts.validate_paths import main as validate_paths

ROOT = Path(__file__).resolve().parents[1]


def catalog() -> dict[str, Any]:
    return yaml.safe_load((ROOT / "catalog.yaml").read_text(encoding="utf-8"))


def test_baseline_is_valid() -> None:
    assert validate() == []


def test_new_client_projects_default_to_local_dev_mcp_writes() -> None:
    shared = yaml.safe_load((ROOT / "mcp/templates/client-mcp-bindings.yaml").read_text(encoding="utf-8"))
    project = yaml.safe_load((ROOT / "templates/client-project/.ai/mcp-bindings.yaml").read_text(encoding="utf-8"))
    profile = yaml.safe_load((ROOT / "mcp/profiles/development.yaml").read_text(encoding="utf-8"))
    permissions = yaml.safe_load((ROOT / "templates/client-project/.ai/permissions.yaml").read_text(encoding="utf-8"))
    environments = yaml.safe_load((ROOT / "policies/environment-policy.yaml").read_text(encoding="utf-8"))

    assert shared["profile"] == project["profile"] == DEFAULT_CLIENT_MCP_PROFILE == "development"
    assert profile["write"] is True
    assert profile["environments"] == ["local", "dev"]
    assert permissions["production_write"] is False
    assert permissions["read"] == permissions["write"] == ["**"]
    assert permissions["never_access"] == permissions["never_modify"]
    assert ".env*" in permissions["never_access"]
    assert environments["local"]["write"] is environments["dev"]["write"] is True
    assert environments["prod"]["write"] is False


def test_plugin_release_metadata_is_coherent() -> None:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    plugin = json.loads((ROOT / "plugins/do-agent/.codex-plugin/plugin.json").read_text(encoding="utf-8"))
    marketplace = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
    plugins_manifest = yaml.safe_load((ROOT / "plugins/manifest.yaml").read_text(encoding="utf-8"))

    assert plugin["name"] == "do-agent"
    assert plugin["version"].split("+", 1)[0] == version
    assert len(plugin["interface"]["defaultPrompt"]) <= 3
    assert plugins_manifest["status"] == "active"
    assert [entry["source"]["path"] for entry in marketplace["plugins"] if entry["name"] == "do-agent"] == [
        "./plugins/do-agent"
    ]


def test_inventory_counts_and_statuses() -> None:
    data = catalog()
    assert len(data["agents"]) == 34
    assert len(data["skills"]) == 272
    assert {item["status"] for item in data["agents"]} <= {
        "active",
        "experimental",
        "planned",
    }
    active_ids = {
        "power-bi-semantic-model-agent",
        "power-bi-report-agent",
        "fabric-data-engineering-agent",
        "databricks-data-engineering-agent",
        "python-application-agent",
        "database-engineering-agent",
        "database-workloads-agent",
    }
    statuses = {item["id"]: item["status"] for item in data["agents"]}
    assert statuses["flask-backend-agent"] == "experimental"
    assert {item["status"] for item in data["skills"] if item["category"] == "flask"} == {"experimental"}
    assert {agent_id: statuses[agent_id] for agent_id in active_ids} == {
        agent_id: "active" for agent_id in active_ids
    }
    requested_categories = {"power-bi", "microsoft-fabric", "databricks", "python", "database/workload"}
    requested_skills = [item for item in data["skills"] if item["category"] in requested_categories]
    assert requested_skills
    assert {item["status"] for item in requested_skills} == {"active"}
    spec_driven = next(item for item in data["skills"] if item["id"] == "do-spec-driven")
    assert spec_driven["status"] == "active"


def test_active_mcps_declare_non_sensitive_readiness_metadata() -> None:
    registry = yaml.safe_load((ROOT / "mcp/registry.yaml").read_text(encoding="utf-8"))
    active_servers = [server for server in registry["servers"] if server["status"] == "active"]
    assert active_servers
    for server in active_servers:
        readiness = server["readiness"]
        preparation = readiness["preparation"]
        authentication = readiness["authentication"]
        assert isinstance(readiness["aliases"], list)
        assert server["transport"] in {"local", "remote"}
        assert preparation["mode"]
        assert preparation["documentation"].startswith("mcp/servers/")
        assert all(isinstance(name, str) and name.isupper() for name in preparation["required_environment_variables"])
        assert isinstance(authentication["oauth_required"], bool)

    by_id = {server["id"]: server for server in active_servers}
    assert by_id["power-bi-local"]["readiness"]["aliases"] == ["powerbi-modeling-mcp"]
    assert by_id["power-bi-report-local"]["readiness"]["aliases"] == ["powerbi-report"]
    assert by_id["fabric-local"]["readiness"]["aliases"] == ["fabric-local"]
    assert by_id["databricks-local"]["readiness"]["aliases"] == ["databricks"]
    for server_id in ("power-bi-local", "power-bi-report-local", "fabric-local", "databricks-local"):
        installation = by_id[server_id]["readiness"]["preparation"]["installation"]
        assert installation["repository"] == "https://github.com/Do-Analytics-Consulting/mcp-kits.git"
        assert len(installation["commit"]) == 40
        assert installation["entrypoint"].endswith(".ps1")
        assert installation["scope"] in {"global", "project"}
    assert by_id["databricks-local"]["readiness"]["preparation"]["installation"]["scope"] == "project"
    assert by_id["databricks-local"]["readiness"]["preparation"]["project_configuration"] == ".codex/config.toml"
    assert by_id["power-bi-local"]["readiness"]["machine_requirements"] == [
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
    for server_id in ("power-bi-report-local", "fabric-local"):
        assert [item["id"] for item in by_id[server_id]["readiness"]["machine_requirements"]] == ["nodejs", "npx"]
        assert by_id[server_id]["readiness"]["machine_requirements"][0]["minimum_version"] == "18"
    assert [item["id"] for item in by_id["databricks-local"]["readiness"]["machine_requirements"]] == [
        "python",
        "git",
        "uv",
    ]
    fabric_core = by_id["fabric-core"]
    assert fabric_core["transport"] == "remote"
    assert fabric_core["readiness"]["preparation"]["mode"] == "remote-oauth"
    assert fabric_core["readiness"]["authentication"] == {"type": "oauth2", "oauth_required": True}


def test_power_automate_capability_is_governed_and_active() -> None:
    registry = yaml.safe_load((ROOT / "mcp/registry.yaml").read_text(encoding="utf-8"))
    flowagent = next(server for server in registry["servers"] if server["id"] == "flowagent")
    desktop_mcp = next(server for server in registry["servers"] if server["id"] == "power-automate-desktop-authoring")
    discovery = yaml.safe_load((ROOT / "adapters/project-discovery.yaml").read_text(encoding="utf-8"))
    profile = next(item for item in discovery["capabilities"] if item["id"] == "power-automate")
    data = catalog()
    agent = next(item for item in data["agents"] if item["id"] == "power-automate-agent")
    catalog_mcp = next(item for item in data["mcps"] if item["id"] == "flowagent")
    manifest = yaml.safe_load(
        (ROOT / "agents/client-delivery/power-automate-agent/manifest.yaml").read_text(encoding="utf-8")
    )

    assert flowagent["status"] == catalog_mcp["status"] == agent["status"] == manifest["status"] == "active"
    skill_ids = {
        "power-automate-architecture", "design-flow-cloud", "design-flow-desktop",
        "automate-ui-desktop", "use-connectors-desktop",
        "diagnose-flow-cloud", "diagnose-flow-desktop", "deliver-power-automate",
    }
    assert skill_ids <= set(agent["dependencies"]) == set(manifest["dependencies"])
    for skill in data["skills"]:
        if skill["id"] in skill_ids:
            skill_manifest = yaml.safe_load((ROOT / skill["path"] / "manifest.yaml").read_text(encoding="utf-8"))
            assert skill["status"] == skill_manifest["status"] == "active"
    assert profile["mcp_preferences"] == ["flowagent", "power-automate-desktop-authoring"]
    assert "flowagent" in agent["allowed_mcps"]
    assert "flowagent" in manifest["mcp"]["allowed_servers"]
    assert desktop_mcp["status"] == "active"
    assert desktop_mcp["readiness"]["aliases"] == ["power-automate-desktop-authoring"]
    assert desktop_mcp["readiness"]["preparation"]["installation"]["scope"] == "global"
    assert desktop_mcp["readiness"]["preparation"]["required_environment_variables"] == []
    assert "power-automate-desktop-authoring" in agent["allowed_mcps"]
    assert "power-automate-desktop-authoring" in manifest["mcp"]["allowed_servers"]
    assert flowagent["readiness"]["aliases"] == ["flowagent"]
    assert flowagent["readiness"]["preparation"]["mode"] == "marketplace-plugin"
    assert flowagent["readiness"]["preparation"]["installation"]["scope"] == "global"


def test_vendored_domain_sources_preserve_provenance_and_license() -> None:
    databricks = list((ROOT / "skills/databricks").glob("*/SKILL.md"))
    assert len(databricks) == 31
    for skill in databricks:
        target = skill.parent
        assert "databricks/databricks-agent-skills" in (target / "UPSTREAM.md").read_text(encoding="utf-8")
        assert (target / "LICENSE").is_file()
        assert (target / "NOTICE").is_file()

    fabric_upstream = {
        "activator-cli", "azmon-mirroredcatalogs-operations-cli", "databricks-migration",
        "dataflows-cli", "deployment-pipelines-authoring-cli", "e2e-fabric-cost-estimation",
        "e2e-medallion-architecture", "eventhouse-cli", "eventschemaset-cli", "eventstream-cli",
        "fabriciq", "fabriciq-ontology-cli", "git-integration-operations-cli", "hdinsight-migration",
        "onelake-catalog-govern-cli", "pipeline-migration", "search-consumption-cli", "spark-cli",
        "sqldb-cli", "sqldw-cli", "synapse-migration", "variable-library-cli",
    }
    assert len(fabric_upstream) == 22
    for identifier in fabric_upstream:
        target = ROOT / "skills/microsoft-fabric" / identifier
        assert "microsoft/skills-for-fabric" in (target / "UPSTREAM.md").read_text(encoding="utf-8")
        assert (target / "LICENSE").is_file()

    power_bi_upstream = {
        "semantic-model-authoring", "powerbi-report-authoring", "powerbi-report-design",
        "powerbi-report-management", "powerbi-report-planning",
    }
    for identifier in power_bi_upstream:
        target = ROOT / "skills/power-bi" / identifier
        assert "microsoft/skills-for-fabric" in (target / "UPSTREAM.md").read_text(encoding="utf-8")
        assert (target / "LICENSE").is_file()


def test_python_skills_reference_normative_sources() -> None:
    references = {
        "python-packaging/references/packaging-checklist.md": "packaging.python.org",
        "python-testing/references/testing-patterns.md": "docs.pytest.org",
        "python-typing/references/typing-boundaries.md": "docs.python.org",
        "python-code-quality/references/quality-gates.md": "docs.astral.sh/ruff",
        "python-security/references/secure-coding-checklist.md": "docs.python.org",
    }
    for relative_path, expected_source in references.items():
        assert expected_source in (ROOT / "skills/python" / relative_path).read_text(encoding="utf-8")


def test_every_component_has_five_evaluation_categories() -> None:
    targets = [
        path.parent
        for path in (ROOT / "agents").rglob("manifest.yaml")
        if "_template" not in path.parts and len(path.relative_to(ROOT).parts) == 4
    ]
    targets += [path.parent for path in (ROOT / "skills").rglob("SKILL.md") if "_template" not in path.parts]
    expected = {"positive", "negative", "boundary", "security", "quality"}
    for target in targets:
        actual = {path.name for path in (target / "evaluations").iterdir() if path.is_dir()}
        assert actual == expected


def test_dependency_cycle_detection() -> None:
    assert find_cycles({"a": ["b"], "b": ["c"], "c": []}) == []
    cycles = find_cycles({"a": ["b"], "b": ["a"]})
    assert cycles and cycles[0][0] == cycles[0][-1]


def test_path_policy_is_deny_by_default() -> None:
    rule = {
        "write": ["agents/domain/example/**"],
        "never_modify": ["**/.env", "policies/**"],
    }
    assert is_allowed("agents/domain/example/README.md", rule)
    assert not is_allowed("policies/path-ownership.yaml", rule)
    assert not is_allowed("agents/other/file.py", rule)
    assert actor_from_branch("agent/example/topic") == "example"
    assert actor_from_branch("human/alice/topic") == "platform-maintainer"
    assert actor_from_branch("codex/platform-maintainer/topic") == "platform-maintainer"
    assert actor_from_branch("codex/platform-maintainer") is None
    assert actor_from_branch("codex/platform-maintainer/topic/extra") is None
    assert actor_from_branch("codex//topic") is None


def test_branch_actor_must_match_declared_actor() -> None:
    assert resolve_actor("agent/example/topic", "example") == "example"
    assert resolve_actor("human/gidalves/topic", "platform-maintainer") == "platform-maintainer"
    assert resolve_actor("codex/platform-maintainer/topic", "other") is None


def test_renamed_source_is_checked_for_ownership(monkeypatch: Any) -> None:
    class DiffResult:
        stdout = "R100\0policies/restricted.yaml\0agents/domain/example/allowed.yaml\0A\0CHANGELOG.md\0"

    monkeypatch.delenv("CHANGED_FILES", raising=False)
    monkeypatch.setattr("scripts.validate_paths.subprocess.run", lambda *args, **kwargs: DiffResult())
    files = changed_files("base")
    assert files == ["policies/restricted.yaml", "agents/domain/example/allowed.yaml", "CHANGELOG.md"]
    assert not all(is_allowed(path, {"write": ["agents/domain/example/**", "CHANGELOG.md"]}) for path in files)


def test_link_checker_ignores_untracked_markdown(tmp_path: Path, monkeypatch: Any) -> None:
    class TrackedResult:
        stdout = "README.md\0"

    (tmp_path / "README.md").write_text("[Guia](README.md)", encoding="utf-8")
    (tmp_path / "ignored.md").write_text("[Ausente](missing.md)", encoding="utf-8")
    monkeypatch.setattr(check_links, "ROOT", tmp_path)
    monkeypatch.setattr(check_links.subprocess, "run", lambda *args, **kwargs: TrackedResult())
    assert check_links.main() == 0


def test_pull_request_requires_changelog(monkeypatch: Any) -> None:
    monkeypatch.setenv("CHANGED_FILES", "README.md")
    monkeypatch.setattr(
        sys,
        "argv",
        ["validate_paths.py", "--branch", "human/gidalves/topic", "--require-changelog"],
    )
    assert validate_paths() == 1

    monkeypatch.setenv("CHANGED_FILES", "README.md\nCHANGELOG.md")
    assert validate_paths() == 0


def test_power_bi_semantic_boundary() -> None:
    path = ROOT / "agents/client-delivery/power-bi-semantic-model-agent/manifest.yaml"
    manifest = yaml.safe_load(path.read_text(encoding="utf-8"))
    forbidden = " ".join(manifest["forbidden_responsibilities"]).lower()
    for term in ["páginas", "visuais", "temas", "bookmarks", "backgrounds"]:
        assert term in forbidden


def test_database_engine_rules_are_specialized() -> None:
    postgresql = (ROOT / "skills/database/postgresql/SKILL.md").read_text(encoding="utf-8")
    sql_server = (ROOT / "skills/database/sql-server/SKILL.md").read_text(encoding="utf-8")
    assert "GIN" in postgresql and "EXPLAIN" in postgresql
    assert "clustered index" in sql_server and "transaction log" in sql_server


def test_production_is_human_gated() -> None:
    data = catalog()
    for entry in data["agents"]:
        manifest = yaml.safe_load((ROOT / entry["path"] / "manifest.yaml").read_text(encoding="utf-8"))
        assert manifest["production_access"] is False
        assert manifest["human_approval_required"] is True


def test_report_is_consistent() -> None:
    report = build_report()
    assert report["agents"]["total"] == 34
    assert report["skills"]["total"] == 272
    assert report["production_access"]["agents_with_direct_access"] == 0


def test_do_brand_official_logo_assets_are_intact() -> None:
    brand = ROOT / "skills/shared/do-brand"
    manifest = yaml.safe_load((brand / "assets/logos/manifest.yaml").read_text(encoding="utf-8"))
    assert len(manifest["assets"]) == 6
    assert manifest["platform_accent"] == "#FA7F03"
    assert set(manifest["official_logo_palette"]) == {"#112638", "#FAA701"}
    for asset in manifest["assets"]:
        path = brand / "assets/logos" / asset["file"]
        assert path.is_file()
        assert hashlib.sha256(path.read_bytes()).hexdigest().upper() == asset["sha256"]
        assert ElementTree.parse(path).getroot().tag.endswith("svg")
    interface = yaml.safe_load((brand / "agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
    for key in ("icon_small", "icon_large"):
        assert (brand / interface[key].removeprefix("./")).is_file()
