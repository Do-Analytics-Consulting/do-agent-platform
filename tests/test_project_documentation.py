from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
PIN = "814b779dc934807786a3ba7f5fb1f614bcf682de"


@pytest.fixture
def setup(tmp_path):
    spec = importlib.util.spec_from_file_location(
        "documentation_runtime", ROOT / "plugins/do-agent/runtime/do_agent.py"
    )
    runtime = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runtime)
    platform = tmp_path / "platform"
    for name in ("templates/project-documentation", "scripts", "contracts"):
        shutil.copytree(ROOT / name, platform / name)
    (platform / "mcp").mkdir()
    shutil.copy2(ROOT / "mcp/registry.yaml", platform / "mcp/registry.yaml")
    shutil.copy2(ROOT / "catalog.yaml", platform / "catalog.yaml")
    project = tmp_path / "project"
    shutil.copytree(ROOT / "templates/client-project/.ai", project / ".ai")
    config = yaml.safe_load((project / ".ai/project.yaml").read_text(encoding="utf-8"))
    config.update(client_id="acme", display_name="ACME", owner="acme", environment="dev")
    (project / ".ai/project.yaml").write_text(yaml.safe_dump(config), encoding="utf-8")
    (project / ".ai/capabilities.yaml").write_text(
        yaml.safe_dump(
            {
                "version": 1,
                "confirmation": {"required": True, "on_mismatch": "block"},
                "capabilities": [
                    {
                        "id": "generic",
                        "label": "Generic",
                        "agent": None,
                        "notes": "",
                        "status": "active",
                        "environments": ["dev"],
                        "skills": [],
                        "mcp_servers": [],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    snapshot = runtime.PlatformSnapshot(platform, runtime.DEFAULT_REPOSITORY, "main", "a" * 40)
    return runtime, snapshot, project


def run(setup, **kwargs):
    runtime, snapshot, project = setup
    return runtime.documentation_project(
        snapshot, project=project, confirmed_client="acme", environment="dev", **kwargs
    )


def update_yaml(path, change):
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(yaml.safe_dump(data), encoding="utf-8")


def test_plan_apply_and_repeat(setup):
    _, snapshot, project = setup
    plan = run(setup)
    assert len(plan["planned"]) == 3
    assert not (project / "docs").exists()
    assert plan["source"]["commit"] == PIN
    applied = run(setup, apply=True, expected_commit=snapshot.commit)
    assert applied["created"] == plan["planned"]
    receipt = project / ".ai/documentation.yaml"
    original = receipt.read_bytes()
    recorded = yaml.safe_load(original)["files"]
    assert len(recorded) == 3
    for entry in recorded:
        assert entry["source"]["commit"] == PIN
        assert entry["sha256"] == hashlib.sha256((project / entry["target"]).read_bytes()).hexdigest()
    repeated = run(setup, apply=True, expected_commit=snapshot.commit)
    assert repeated["created"] == []
    assert len(repeated["preserved"]) == 3
    assert receipt.read_bytes() == original


@pytest.mark.parametrize(
    "status,environment,count",
    [("active", "dev", 7), ("disabled", "dev", 3), ("planned", "dev", 3), ("active", "hml", 3)],
)
def test_effective_capability_selection(setup, status, environment, count):
    _, _, project = setup
    update_yaml(
        project / ".ai/capabilities.yaml",
        lambda data: data["capabilities"].append(
            {
                "id": "power-bi-report",
                "label": "BI",
                "agent": None,
                "notes": "",
                "status": status,
                "environments": [environment],
                "skills": [],
                "mcp_servers": [],
            }
        ),
    )
    assert len(run(setup)["planned"]) == count


def test_preserve_filled_documents_and_no_false_provenance(setup):
    _, snapshot, project = setup
    docs = project / "custom/reference"
    docs.mkdir(parents=True)
    original = b"# Real client architecture\r\nfilled\r\n"
    (docs / "arquitetura.md").write_bytes(original)
    result = run(setup, destination="custom/reference", apply=True, expected_commit=snapshot.commit)
    assert result["preserved"] == ["custom/reference/arquitetura.md"]
    assert result["review_required"] == result["preserved"]
    assert (docs / "arquitetura.md").read_bytes() == original
    receipt = yaml.safe_load((project / ".ai/documentation.yaml").read_text(encoding="utf-8"))
    assert all(item["target"] != "custom/reference/arquitetura.md" for item in receipt["files"])


@pytest.mark.parametrize(
    "destination",
    ["../escape", "/absolute", "C:/escape", ".ai/docs", "docs/.git/data", "secrets/docs", "docs/.env-data"],
)
def test_unsafe_destination(setup, destination):
    runtime, _, _ = setup
    with pytest.raises(runtime.DoAgentError):
        run(setup, destination=destination)


@pytest.mark.parametrize(
    "key,value",
    [
        ("read", []),
        ("write", []),
        ("never_access", ["docs/**"]),
        ("never_modify", ["docs/**"]),
        ("never_access", [".ai/documentation.yaml"]),
    ],
)
def test_permission_preflight_no_mutation(setup, key, value):
    runtime, snapshot, project = setup
    update_yaml(project / ".ai/permissions.yaml", lambda data: data.update({key: value}))
    result = run(setup)
    assert result["blocked"]
    with pytest.raises(runtime.DoAgentError):
        run(setup, apply=True, expected_commit=snapshot.commit)
    assert not (project / "docs").exists()


@pytest.mark.parametrize("change", ["default", "type", "hash", "repo", "ref", "duplicate", "source", "target"])
def test_reject_invalid_permissions_or_manifest(setup, change):
    runtime, snapshot, project = setup
    if change in {"default", "type"}:
        update_yaml(
            project / ".ai/permissions.yaml",
            lambda data: data.update({"default": "allow"} if change == "default" else {"read": "**"}),
        )
    else:

        def mutate(data):
            if change == "hash":
                data["files"][0]["sha256"] = "0" * 64
            elif change == "repo":
                data["source"]["repository"] = "https://github.com/untrusted/repo.git"
            elif change == "ref":
                data["source"]["ref"] = "main"
            elif change == "duplicate":
                data["files"][1]["target"] = data["files"][0]["target"].upper()
            elif change == "source":
                data["files"][0]["source"] = "scripts/example.md"
            else:
                data["files"][0]["target"] = "../escape.md"

        update_yaml(snapshot.path / "templates/project-documentation/manifest.yaml", mutate)
    with pytest.raises(runtime.DoAgentError):
        run(setup)
    assert not (project / "docs").exists()


def test_confirmation_prod_and_stale_snapshot(setup):
    runtime, snapshot, project = setup
    with pytest.raises(runtime.DoAgentError):
        runtime.documentation_project(snapshot, project=project, confirmed_client="other", environment="dev")
    with pytest.raises(runtime.DoAgentError):
        runtime.documentation_project(snapshot, project=project, confirmed_client="acme", environment="prod")
    with pytest.raises(runtime.DoAgentError):
        run(setup, apply=True, expected_commit="stale")


def test_rollback_late_failure_and_preserve_receipt(setup, monkeypatch):
    runtime, snapshot, project = setup
    receipt = project / ".ai/documentation.yaml"
    original = b"files: []\n"
    receipt.write_bytes(original)
    original_open = Path.open

    def fail(path, mode="r", *args, **kwargs):
        if mode == "xb" and path.name == "implantacao.md":
            raise OSError("late failure")
        return original_open(path, mode, *args, **kwargs)

    monkeypatch.setattr(Path, "open", fail)
    with pytest.raises(runtime.DoAgentError):
        run(setup, apply=True, expected_commit=snapshot.commit)
    assert not list((project / "docs").glob("*.md"))
    assert receipt.read_bytes() == original


def test_receipt_retains_original_source_when_snapshot_changes(setup):
    _, snapshot, project = setup
    run(setup, apply=True, expected_commit=snapshot.commit)
    original = (project / ".ai/documentation.yaml").read_bytes()
    update_yaml(
        snapshot.path / "templates/project-documentation/manifest.yaml",
        lambda data: data["source"].update(commit="b" * 40, ref="b" * 40),
    )
    run(setup, apply=True, expected_commit=snapshot.commit)
    assert (project / ".ai/documentation.yaml").read_bytes() == original


def test_target_directory_conflict(setup):
    runtime, snapshot, project = setup
    (project / "docs/arquitetura.md").mkdir(parents=True)
    assert run(setup)["conflicts"] == ["docs/arquitetura.md"]
    with pytest.raises(runtime.DoAgentError):
        run(setup, apply=True, expected_commit=snapshot.commit)
    assert not (project / "docs/fontes-dados.md").exists()


def test_cli_wiring(setup, monkeypatch, capsys):
    runtime, snapshot, project = setup
    monkeypatch.setattr(runtime, "fetch_platform", lambda *args: snapshot)
    args = ["documentation", "--project", str(project), "--confirm-client", "acme", "--environment", "dev"]
    assert runtime.main(args) == 0
    assert json.loads(capsys.readouterr().out)["status"] == "planned"
    assert runtime.main([*args, "--apply", "--expected-commit", snapshot.commit]) == 0
    assert len(json.loads(capsys.readouterr().out)["created"]) == 3


def test_staging_permission_and_conflict(setup):
    runtime, snapshot, project = setup
    update_yaml(project / ".ai/permissions.yaml", lambda data: data.update(write=["docs/**", ".ai/documentation.yaml"]))
    result = run(setup)
    assert result["blocked"] == [{"target": ".ai/documentation.yaml.pending", "reason": ["write"]}]
    with pytest.raises(runtime.DoAgentError):
        run(setup, apply=True, expected_commit=snapshot.commit)
    update_yaml(project / ".ai/permissions.yaml", lambda data: data.update(write=["**"]))
    staging = project / ".ai/documentation.yaml.pending"
    staging.write_bytes(b"other process")
    assert run(setup)["conflicts"] == [".ai/documentation.yaml.pending"]
    assert staging.read_bytes() == b"other process"


@pytest.mark.parametrize(
    "blocked",
    [".ai/project.yaml", ".ai/capabilities.yaml", ".ai/agents.yaml", ".ai/mcp-bindings.yaml", ".ai/brand/brand.yaml"],
)
def test_context_permissions_before_reads(setup, monkeypatch, blocked):
    _, _, project = setup
    if blocked == ".ai/brand/brand.yaml":
        update_yaml(project / ".ai/capabilities.yaml", lambda data: data["capabilities"][0].update(id="brand"))
    update_yaml(project / ".ai/permissions.yaml", lambda data: data.update(never_access=[blocked]))
    original_read = Path.read_bytes
    original_text = Path.read_text

    def read_bytes(path, *args, **kwargs):
        assert path != project / blocked
        return original_read(path, *args, **kwargs)

    def read_text(path, *args, **kwargs):
        assert path != project / blocked
        return original_text(path, *args, **kwargs)

    monkeypatch.setattr(Path, "read_bytes", read_bytes)
    monkeypatch.setattr(Path, "read_text", read_text)
    assert run(setup)["blocked"]


def test_symlink_rejected_before_target_read(setup, monkeypatch):
    runtime, _, project = setup
    original = Path.is_symlink
    monkeypatch.setattr(Path, "is_symlink", lambda path: path == project / "docs" or original(path))
    with pytest.raises(runtime.DoAgentError, match="link"):
        run(setup)


def test_late_file_race_never_overwrites(setup, monkeypatch):
    runtime, snapshot, project = setup
    original_open = Path.open
    raced = project / "docs/implantacao.md"

    def race(path, mode="r", *args, **kwargs):
        if path == raced and mode == "xb":
            with original_open(path, "wb") as output:
                output.write(b"another writer")
        return original_open(path, mode, *args, **kwargs)

    monkeypatch.setattr(Path, "open", race)
    with pytest.raises(runtime.DoAgentError):
        run(setup, apply=True, expected_commit=snapshot.commit)
    assert raced.read_bytes() == b"another writer"
    assert not (project / "docs/arquitetura.md").exists()
    assert not (project / "docs/fontes-dados.md").exists()
    assert not (project / ".ai/documentation.yaml").exists()


def test_forbidden_directory_permission_matches_descendants(setup):
    _, _, project = setup
    update_yaml(project / ".ai/permissions.yaml", lambda data: data.update(never_access=["docs"]))
    assert run(setup)["blocked"]


def test_generic_least_privilege_needs_no_brand_access(setup):
    _, snapshot, project = setup
    update_yaml(
        project / ".ai/permissions.yaml",
        lambda data: data.update(
            read=[
                ".ai/project.yaml",
                ".ai/capabilities.yaml",
                ".ai/agents.yaml",
                ".ai/mcp-bindings.yaml",
                ".ai/documentation.yaml",
                ".ai/documentation.yaml.pending",
                "docs/**",
            ],
            write=["docs/**", ".ai/documentation.yaml", ".ai/documentation.yaml.pending"],
        ),
    )
    assert len(run(setup, apply=True, expected_commit=snapshot.commit)["created"]) == 3


def test_receipt_replacement_failure_restores_all_new_documents(setup, monkeypatch):
    runtime, snapshot, project = setup
    receipt = project / ".ai/documentation.yaml"
    original = b"files: []\n"
    receipt.write_bytes(original)

    def fail(*args):
        raise OSError("receipt replace failed")

    monkeypatch.setattr(runtime.os, "replace", fail)
    with pytest.raises(runtime.DoAgentError):
        run(setup, apply=True, expected_commit=snapshot.commit)
    assert receipt.read_bytes() == original
    assert not (project / "docs").exists()
    assert not (project / ".ai/documentation.yaml.pending").exists()
