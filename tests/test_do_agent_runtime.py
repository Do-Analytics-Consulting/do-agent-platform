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


def test_resolve_returns_only_requested_active_capability(tmp_path: Path) -> None:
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
        capability_ids=["microsoft-fabric"],
        task="Criar um pipeline no Fabric",
    )

    assert context["platform"]["commit"] == "abc123"
    assert context["task"] == "Criar um pipeline no Fabric"
    assert [item["id"] for item in context["capabilities"]] == ["microsoft-fabric"]
    assert context["agents"] == ["fabric-data-engineering-agent"]
    assert context["skills"] == ["fabric-architecture", "fabric-lakehouse", "fabric-pipelines"]
    assert context["mcp_servers"] == ["fabric-core"]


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
