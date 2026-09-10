#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = ["PyYAML>=6.0,<7", "jsonschema>=4.23,<5"]
# ///
"""Bootstrap and resolve governed client projects from a GitHub platform snapshot."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from types import ModuleType
from typing import Any, NamedTuple
from urllib.parse import urlparse

import yaml

DEFAULT_REPOSITORY = "https://github.com/Do-Analytics-Consulting/do-agent-platform.git"
ENVIRONMENTS = {"local", "dev", "hml", "prod"}


class DoAgentError(RuntimeError):
    """Raised when do-agent cannot continue safely."""


class PlatformSnapshot(NamedTuple):
    path: Path
    repository: str
    ref: str
    commit: str


def _run_git(arguments: list[str], cwd: Path) -> str:
    try:
        result = subprocess.run(
            ["git", *arguments],
            cwd=cwd,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        detail = getattr(exc, "stderr", None) or str(exc)
        raise DoAgentError(f"falha ao consultar o GitHub: {detail.strip()}") from exc
    return result.stdout.strip()


def _validate_github_repository(repository: str) -> None:
    parsed = urlparse(repository)
    if parsed.scheme != "https" or parsed.hostname != "github.com" or not parsed.path.strip("/"):
        raise DoAgentError("a plataforma deve usar uma URL HTTPS do github.com")


def default_cache_dir() -> Path:
    configured = os.environ.get("DO_AGENT_CACHE_DIR")
    return Path(configured) if configured else Path(tempfile.gettempdir()) / "do-agent/platform"


def fetch_platform(
    repository: str = DEFAULT_REPOSITORY,
    ref: str = "main",
    cache_dir: Path | None = None,
) -> PlatformSnapshot:
    """Fetch one GitHub ref into an isolated cache and return its exact commit."""
    _validate_github_repository(repository)
    if not ref.strip():
        raise DoAgentError("a referência da plataforma não pode ser vazia")
    cache_root = (cache_dir or default_cache_dir()).resolve()
    cache_key = hashlib.sha256(f"{repository}\n{ref}".encode()).hexdigest()[:16]
    target = cache_root / cache_key
    target.mkdir(parents=True, exist_ok=True)

    if not (target / ".git").is_dir():
        _run_git(["init"], target)
        _run_git(["remote", "add", "origin", repository], target)
    elif _run_git(["remote", "get-url", "origin"], target) != repository:
        raise DoAgentError(f"cache aponta para outro repositório: {target}")

    _run_git(["fetch", "--depth", "1", "origin", ref], target)
    _run_git(["checkout", "--detach", "--force", "FETCH_HEAD"], target)
    commit = _run_git(["rev-parse", "HEAD"], target)
    required = [target / "catalog.yaml", target / "templates/client-project/.ai"]
    missing = [str(path.relative_to(target)) for path in required if not path.exists()]
    if missing:
        raise DoAgentError(f"snapshot da plataforma incompleto: {', '.join(missing)}")
    return PlatformSnapshot(target, repository, ref, commit)


def _load_yaml(path: Path) -> dict[str, Any]:
    value = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise DoAgentError(f"YAML inválido: {path}")
    return value


def _write_yaml(path: Path, value: dict[str, Any]) -> None:
    path.write_text(
        yaml.safe_dump(value, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )


def bootstrap_project(
    snapshot: PlatformSnapshot,
    *,
    project: Path,
    mode: str,
    client_id: str,
    display_name: str,
    environment: str,
    confirmed_client: str,
) -> dict[str, Any]:
    """Create .ai from the selected platform without overwriting project files."""
    if mode not in {"init", "adopt"}:
        raise DoAgentError(f"modo inválido: {mode}")
    if not client_id.strip() or not display_name.strip():
        raise DoAgentError("cliente e nome de exibição são obrigatórios")
    if confirmed_client.strip() != client_id.strip():
        raise DoAgentError("cliente confirmado diverge do cliente informado")
    environment = environment.lower().strip()
    if environment not in ENVIRONMENTS:
        raise DoAgentError(f"ambiente inválido: {environment}")

    project = project.resolve()
    if mode == "adopt" and (not project.is_dir() or not any(project.iterdir())):
        raise DoAgentError("adopt exige um projeto existente e não vazio")
    if mode == "init" and project.is_dir() and any(project.iterdir()):
        raise DoAgentError("projeto não está vazio; use adopt")
    if (project / ".ai").exists():
        raise DoAgentError(f"projeto já possui .ai: {project}")

    source_ai = snapshot.path / "templates/client-project/.ai"
    if not source_ai.is_dir():
        raise DoAgentError("template .ai ausente no snapshot da plataforma")
    project.mkdir(parents=True, exist_ok=True)
    temporary_ai = project / ".do-agent-ai.tmp"
    if temporary_ai.exists():
        raise DoAgentError(f"bootstrap incompleto anterior encontrado: {temporary_ai}")

    try:
        shutil.copytree(source_ai, temporary_ai)
        project_config = _load_yaml(temporary_ai / "project.yaml")
        project_config.update(
            client_id=client_id.strip(),
            display_name=display_name.strip(),
            environment=environment,
        )
        _write_yaml(temporary_ai / "project.yaml", project_config)

        platform_config = _load_yaml(temporary_ai / "agent-platform.yaml")
        platform_config.update(
            repository=snapshot.repository,
            ref=snapshot.ref,
            commit=snapshot.commit,
        )
        _write_yaml(temporary_ai / "agent-platform.yaml", platform_config)
        temporary_ai.rename(project / ".ai")
    except Exception:
        if temporary_ai.exists():
            shutil.rmtree(temporary_ai)
        raise

    created = [".ai"]
    preserved: list[str] = []
    agents_path = project / "AGENTS.md"
    if agents_path.exists():
        preserved.append("AGENTS.md")
    else:
        agents_path.write_text(
            "# Do Agent\n\n"
            "Este projeto usa o plugin do-agent. Antes de planejar, usar ferramentas ou editar, "
            "execute a validação do contexto e respeite `.ai/`.\n",
            encoding="utf-8",
        )
        created.append("AGENTS.md")

    return {
        "mode": mode,
        "project": str(project),
        "created": created,
        "preserved": preserved,
        "platform": {
            "repository": snapshot.repository,
            "ref": snapshot.ref,
            "commit": snapshot.commit,
        },
    }


def _load_preflight(snapshot: PlatformSnapshot) -> ModuleType:
    path = snapshot.path / "scripts/client_preflight.py"
    if not path.is_file():
        raise DoAgentError("client_preflight.py ausente no snapshot da plataforma")
    module_name = f"do_agent_client_preflight_{snapshot.commit[:12]}"
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise DoAgentError("não foi possível carregar o preflight da plataforma")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def validate_project(
    snapshot: PlatformSnapshot,
    *,
    project: Path,
    confirmed_client: str,
    environment: str,
) -> dict[str, Any]:
    preflight = _load_preflight(snapshot)
    try:
        context = preflight.load_client_context(project, confirmed_client, environment)
    except ValueError as exc:
        raise DoAgentError(str(exc)) from exc
    context["platform"] = {
        "repository": snapshot.repository,
        "ref": snapshot.ref,
        "commit": snapshot.commit,
    }
    return context


def _unique(values: list[str]) -> list[str]:
    return list(dict.fromkeys(value for value in values if value))


def resolve_context(
    snapshot: PlatformSnapshot,
    *,
    project: Path,
    confirmed_client: str,
    environment: str,
    capability_ids: list[str],
    task: str,
) -> dict[str, Any]:
    if not task.strip():
        raise DoAgentError("a tarefa não pode ser vazia")
    requested = _unique([item.strip() for item in capability_ids])
    if not requested:
        raise DoAgentError("informe ao menos uma capability")
    validated = validate_project(
        snapshot,
        project=project,
        confirmed_client=confirmed_client,
        environment=environment,
    )
    available = {item["id"]: item for item in validated["capabilities"]}
    selected: list[dict[str, Any]] = []
    for capability_id in requested:
        capability = available.get(capability_id)
        if capability is None:
            raise DoAgentError(f"capability não configurada: {capability_id}")
        if capability["status"] != "active":
            raise DoAgentError(f"capability {capability_id} não está ativa: {capability['status_label']}")
        selected.append(capability)

    return {
        "task": task.strip(),
        "project": validated["confirmation"],
        "platform": validated["platform"],
        "capabilities": selected,
        "agents": _unique([item["agent"] for item in selected if item["agent"]]),
        "skills": _unique([skill for item in selected for skill in item["skills"]]),
        "mcp_servers": _unique([server for item in selected for server in item["mcp_servers"]]),
    }


def _add_platform_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--platform-repo", default=DEFAULT_REPOSITORY)
    parser.add_argument("--platform-ref", default="main")
    parser.add_argument("--cache-dir", type=Path)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="do-agent")
    subparsers = parser.add_subparsers(dest="command", required=True)

    for command in ("init", "adopt"):
        current = subparsers.add_parser(command)
        current.add_argument("--project", type=Path, required=True)
        current.add_argument("--client-id", required=True)
        current.add_argument("--display-name", required=True)
        current.add_argument("--environment", required=True)
        current.add_argument("--confirm-client", required=True)
        _add_platform_arguments(current)

    validate = subparsers.add_parser("validate")
    validate.add_argument("--project", type=Path, required=True)
    validate.add_argument("--confirm-client", required=True)
    validate.add_argument("--environment", required=True)
    _add_platform_arguments(validate)

    resolve = subparsers.add_parser("resolve")
    resolve.add_argument("--project", type=Path, required=True)
    resolve.add_argument("--confirm-client", required=True)
    resolve.add_argument("--environment", required=True)
    resolve.add_argument("--capability", action="append", required=True)
    resolve.add_argument("--task", required=True)
    _add_platform_arguments(resolve)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        snapshot = fetch_platform(args.platform_repo, args.platform_ref, args.cache_dir)
        if args.command in {"init", "adopt"}:
            result = bootstrap_project(
                snapshot,
                project=args.project,
                mode=args.command,
                client_id=args.client_id,
                display_name=args.display_name,
                environment=args.environment,
                confirmed_client=args.confirm_client,
            )
        elif args.command == "validate":
            result = validate_project(
                snapshot,
                project=args.project,
                confirmed_client=args.confirm_client,
                environment=args.environment,
            )
        else:
            result = resolve_context(
                snapshot,
                project=args.project,
                confirmed_client=args.confirm_client,
                environment=args.environment,
                capability_ids=args.capability,
                task=args.task,
            )
    except DoAgentError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
