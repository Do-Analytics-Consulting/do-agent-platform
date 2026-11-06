#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = ["PyYAML>=6.0,<7", "jsonschema>=4.23,<5"]
# ///
"""Bootstrap and resolve governed client projects from a GitHub platform snapshot."""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
from types import ModuleType
from typing import Any, NamedTuple
from urllib.parse import urlparse

import yaml

DEFAULT_REPOSITORY = "https://github.com/Do-Analytics-Consulting/do-agent-platform.git"
MCP_KITS_REPOSITORY = "https://github.com/Do-Analytics-Consulting/mcp-kits.git"
ENVIRONMENTS = {"local", "dev", "hml", "prod"}
INVALID_OWNER_VALUES = {"", "replace-me", "client-project"}
READY_STATUSES = {"active", "experimental"}
DISCOVERY_RULE_KINDS = {
    "directory_names",
    "directory_suffixes",
    "file_extensions",
    "file_names",
    "path_globs",
    "text_terms",
}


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


def default_mcp_kits_dir() -> Path:
    """Return a durable local location for global MCP executables."""
    configured = os.environ.get("DO_AGENT_MCP_KITS_DIR")
    if configured:
        return Path(configured)
    local_app_data = os.environ.get("LOCALAPPDATA")
    base = Path(local_app_data) if local_app_data else Path.home() / "AppData" / "Local"
    return base / "do-agent" / "mcp-kits"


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


def _mcp_configuration_entries(path: Path) -> tuple[dict[str, set[str]], bool]:
    """Return declared MCP names and environment-variable names only."""
    try:
        content = path.read_text(encoding="utf-8")
        if path.suffix.lower() == ".json":
            data = json.loads(content)
            sections = [data.get("mcpServers", {}), data.get("mcp_servers", {})]
        elif path.suffix.lower() == ".toml":
            data = tomllib.loads(content)
            sections = [data.get("mcp_servers", {})]
        else:
            return {}, True
    except (OSError, UnicodeDecodeError, ValueError, tomllib.TOMLDecodeError):
        return {}, True

    entries: dict[str, set[str]] = {}
    for section in sections:
        if not isinstance(section, dict):
            continue
        for name, value in section.items():
            if not isinstance(name, str):
                continue
            env = value.get("env", {}) if isinstance(value, dict) else {}
            entries[name] = {key for key in env if isinstance(key, str)} if isinstance(env, dict) else set()
    return entries, False


def _mcp_configuration_inventory(project: Path) -> tuple[dict[str, dict[str, set[str]]], bool]:
    """Inspect only configured server and environment-variable names by scope."""
    locations: dict[str, list[Path]] = {
        "project": [project / ".mcp.json", project / ".codex" / "config.toml"],
        "global": [Path.home() / ".codex" / "config.toml"],
    }
    app_data = os.environ.get("APPDATA")
    if app_data:
        locations["global"].append(Path(app_data) / "Codex" / "config.toml")

    inventory: dict[str, dict[str, set[str]]] = {scope: {} for scope in locations}
    unreadable = False
    seen: set[Path] = set()
    for scope, paths in locations.items():
        for path in paths:
            resolved = path.resolve(strict=False)
            if resolved in seen or not path.is_file():
                continue
            seen.add(resolved)
            entries, failed = _mcp_configuration_entries(path)
            inventory[scope].update(entries)
            unreadable = unreadable or failed
    return inventory, unreadable


def _declared_machine_requirements(readiness: dict[str, Any]) -> list[dict[str, str]]:
    """Expose only allowlisted, non-sensitive machine requirement fields."""
    details: list[dict[str, str]] = []
    for requirement in readiness.get("machine_requirements", []):
        if not isinstance(requirement, dict) or not isinstance(requirement.get("id"), str):
            continue
        detail = {"id": requirement["id"]}
        for key in ("minimum_version", "reason"):
            if isinstance(requirement.get(key), str):
                detail[key] = requirement[key]
        details.append(detail)
    return details


def _mcp_details(snapshot: PlatformSnapshot, project: Path, server_ids: list[str]) -> list[dict[str, Any]]:
    """Describe readiness from catalog data and non-sensitive local evidence."""
    registry = _load_yaml(snapshot.path / "mcp/registry.yaml")
    servers = {item.get("id"): item for item in registry.get("servers", []) if isinstance(item, dict)}
    inventory, unreadable_configuration = _mcp_configuration_inventory(project)
    details: list[dict[str, Any]] = []

    for server_id in server_ids:
        server = servers.get(server_id)
        if not isinstance(server, dict):
            raise DoAgentError(f"MCP ausente do catálogo: {server_id}")
        readiness = server.get("readiness")
        if not isinstance(readiness, dict):
            details.append({"id": server_id, "state": "not-applicable"})
            continue
        preparation = readiness.get("preparation")
        if not isinstance(preparation, dict):
            preparation = {}
        authentication = readiness.get("authentication")
        if not isinstance(authentication, dict):
            authentication = {}
        aliases = [str(item) for item in readiness.get("aliases", []) if isinstance(item, str)]
        machine_requirements = _declared_machine_requirements(readiness)
        installation = preparation.get("installation")
        if not isinstance(installation, dict):
            installation = {}
        scope = installation.get("scope")
        configured_entries = (
            inventory.get(scope, {})
            if scope in {"project", "global"}
            else {**inventory["project"], **inventory["global"]}
        )
        configured_alias = next((name for name in [server_id, *aliases] if name in configured_entries), None)
        configured = configured_alias is not None
        configured_env = configured_entries.get(configured_alias, set()) if configured_alias else set()

        if configured and authentication.get("oauth_required"):
            state = "needs-auth"
        elif configured and authentication.get("type") == "local-profile":
            state = "configured-unverified" if "DATABRICKS_CONFIG_PROFILE" in configured_env else "needs-configuration"
        elif configured and server.get("transport") == "local":
            state = "ready"
        elif configured:
            state = "needs-configuration"
        elif unreadable_configuration:
            state = "configured-unverified"
        elif server.get("transport") == "local":
            state = "needs-install"
        else:
            state = "needs-configuration"

        details.append({
            "id": server_id,
            "state": state,
            "transport": server.get("transport"),
            "aliases": aliases,
            "machine_requirements": machine_requirements,
            "preparation": {
                key: preparation[key]
                for key in ("mode", "kit", "documentation", "project_configuration", "required_environment_variables")
                if key in preparation
            },
            "authentication": {key: authentication[key] for key in ("type", "oauth_required") if key in authentication},
        })
    return details


def _cli_catalog(snapshot: PlatformSnapshot) -> list[dict[str, Any]]:
    path = snapshot.path / "adapters/power-bi-cli.yaml"
    if not path.is_file():
        return []
    registry = _load_yaml(path)
    if registry.get("version") != 1 or not isinstance(registry.get("tools"), list):
        raise DoAgentError("catálogo de CLIs Power BI inválido")
    return registry["tools"]


def _cli_details(snapshot: PlatformSnapshot, capability_ids: list[str]) -> list[dict[str, Any]]:
    """Probe only catalogued executables; do not connect, download or mutate."""
    selected = set(capability_ids)
    details: list[dict[str, Any]] = []
    for tool in _cli_catalog(snapshot):
        if not selected.intersection(tool.get("capabilities", [])):
            continue
        _, tool = _cli_installation_plan(snapshot, str(tool.get("id", "")))
        executable = shutil.which(str(tool["command"]))
        state = "needs-install"
        detected_version = None
        if executable:
            try:
                result = subprocess.run(
                    [executable, "--version"], capture_output=True, text=True, timeout=10, check=False,
                )
                match = re.search(r"(?<!\d)\d+\.\d+\.\d+(?!\d)", result.stdout + result.stderr)
                detected_version = match.group(0) if match else None
                state = (
                    "ready" if result.returncode == 0 and detected_version == tool["version"]
                    else "unsupported-version" if result.returncode == 0 and detected_version else "unverified"
                )
            except (OSError, subprocess.TimeoutExpired):
                state = "unverified"
        details.append({
            "id": tool["id"], "state": state, "command": tool["command"],
            "required_version": tool["version"], "detected_version": detected_version,
            "manager": tool["manager"], "package": tool["package"],
            "registry": tool["registry"], "project": tool["project"],
        })
    return details


def _load_discovery_profiles(snapshot: PlatformSnapshot) -> dict[str, Any]:
    path = snapshot.path / "adapters/project-discovery.yaml"
    if not path.is_file():
        raise DoAgentError("adaptador de descoberta ausente no snapshot da plataforma")
    registry = _load_yaml(path)
    if registry.get("version") != 1 or not isinstance(registry.get("capabilities"), list):
        raise DoAgentError(f"adaptador de descoberta inválido: {path}")
    return registry


def _project_inventory(project: Path, registry: dict[str, Any]) -> dict[str, Any]:
    excluded = {str(item).lower() for item in registry.get("excluded_directories", [])}
    text_extensions = {str(item).lower() for item in registry.get("text_extensions", [])}
    max_text_bytes = int(registry.get("max_text_bytes", 512_000))
    directories: list[tuple[str, str]] = []
    files: list[tuple[str, str, str]] = []
    text_files: list[tuple[str, str]] = []

    for path in sorted(project.rglob("*"), key=lambda item: str(item).lower()):
        relative = path.relative_to(project)
        if any(part.lower() in excluded for part in relative.parts):
            continue
        relative_text = relative.as_posix()
        if path.is_dir():
            directories.append((relative_text, path.name.lower()))
            continue
        if not path.is_file():
            continue
        name = path.name.lower()
        suffix = path.suffix.lower()
        files.append((relative_text, name, suffix))
        if suffix not in text_extensions:
            continue
        try:
            if path.stat().st_size <= max_text_bytes:
                text_files.append((relative_text, path.read_text(encoding="utf-8", errors="ignore").lower()))
        except OSError:
            continue
    return {"directories": directories, "files": files, "text_files": text_files}


def _profile_evidence(profile: dict[str, Any], inventory: dict[str, Any]) -> tuple[int, list[dict[str, Any]]]:
    rules = profile.get("signals", {})
    unknown = set(rules) - DISCOVERY_RULE_KINDS
    if unknown:
        raise DoAgentError(
            f"regras de descoberta desconhecidas em {profile.get('id', '<sem-id>')}: {', '.join(sorted(unknown))}"
        )
    evidence: list[dict[str, Any]] = []
    score = 0

    def record(kind: str, path: str, signal: str, weight: int) -> None:
        nonlocal score
        score += weight
        evidence.append({"kind": kind, "path": path, "signal": signal, "weight": weight})

    directories = inventory["directories"]
    files = inventory["files"]
    for rule in rules.get("directory_names", []):
        value = str(rule["value"]).lower()
        match = next((path for path, name in directories if name == value), None)
        if match:
            record("directory", match, value, int(rule["weight"]))
    for rule in rules.get("directory_suffixes", []):
        value = str(rule["value"]).lower()
        match = next((path for path, name in directories if name.endswith(value)), None)
        if match:
            record("directory", match, value, int(rule["weight"]))
    for rule in rules.get("file_extensions", []):
        value = str(rule["value"]).lower()
        match = next((path for path, _name, suffix in files if suffix == value), None)
        if match:
            record("file", match, value, int(rule["weight"]))
    for rule in rules.get("file_names", []):
        value = str(rule["value"]).lower()
        match = next((path for path, name, _suffix in files if name == value), None)
        if match:
            record("file", match, value, int(rule["weight"]))
    for rule in rules.get("path_globs", []):
        value = str(rule["value"]).lower()
        paths = [path for path, _name in directories] + [path for path, _name, _suffix in files]
        match = next((path for path in paths if fnmatch.fnmatch(path.lower(), value)), None)
        if match:
            record("path", match, value, int(rule["weight"]))
    for rule in rules.get("text_terms", []):
        value = str(rule["value"]).lower()
        pattern = re.compile(rf"(?<![a-z0-9]){re.escape(value)}(?![a-z0-9])")
        match = next(
            (path for path, content in inventory["text_files"] if pattern.search(f"{path.lower()}\n{content}")),
            None,
        )
        if match:
            record("text", match, value, int(rule["weight"]))
    return score, evidence


def _resolve_skill_dependencies(
    skill_ids: list[str], catalog_skills: dict[str, dict[str, Any]], allowed_statuses: set[str],
) -> list[str]:
    """Validate the closure before mutation, preserving root order and dependency declaration order."""
    resolved = dict.fromkeys(skill_ids)
    visited: set[str] = set()
    visiting: list[str] = []

    def visit(skill_id: str) -> None:
        if skill_id in visiting:
            raise DoAgentError(f"ciclo de dependências de skills: {' -> '.join([*visiting, skill_id])}")
        if skill_id in visited:
            return
        skill = catalog_skills.get(skill_id)
        if skill is None:
            raise DoAgentError(f"skill não registrada: {skill_id}")
        if skill.get("status") not in allowed_statuses:
            raise DoAgentError(f"skill {skill_id} indisponível: {skill.get('status', 'sem status')}")
        visiting.append(skill_id)
        for dependency in skill.get("dependencies", []):
            resolved.setdefault(dependency, None)
            visit(dependency)
        visiting.pop()
        visited.add(skill_id)

    for skill_id in skill_ids:
        visit(skill_id)
    return list(resolved)


def _profile_readiness(profile: dict[str, Any], catalog: dict[str, Any]) -> tuple[str, list[str]]:
    agents = {item["id"]: item for item in catalog.get("agents", [])}
    skills = {item["id"]: item for item in catalog.get("skills", [])}
    agent_id = profile.get("agent")
    agent = agents.get(agent_id)
    if agent is None:
        return "blocked", [f"agente não registrado: {agent_id}"]
    blockers: list[str] = []
    if agent.get("status") not in READY_STATUSES:
        blockers.append(f"agente {agent_id}: {agent.get('status', 'sem status')}")
    # Resolve each root separately so readiness reports every unavailable dependency, not only the first.
    for skill_id in agent.get("dependencies", []):
        try:
            _resolve_skill_dependencies([skill_id], skills, READY_STATUSES)
        except DoAgentError as exc:
            if str(exc) not in blockers:
                blockers.append(str(exc))
    if not blockers:
        return "ready", []
    if agent.get("status") == "planned":
        return "planned", blockers
    return "blocked", blockers


def _intent_evidence(intent: str, terms: list[Any]) -> list[dict[str, Any]]:
    """Return declared-intent terms found with word boundaries, without inferring intent."""
    evidence: list[dict[str, Any]] = []
    for raw_term in terms:
        term = str(raw_term).strip().lower()
        if not term:
            continue
        pattern = re.compile(rf"(?<![a-z0-9]){re.escape(term)}(?![a-z0-9])")
        if pattern.search(intent.lower()):
            evidence.append({"kind": "intent", "signal": term})
    return evidence


def plan_project_intent(snapshot: PlatformSnapshot, intent: str, project: Path | None = None) -> dict[str, Any]:
    """Map an explicit project brief to governed capabilities without changing files."""
    summary = intent.strip()
    if not summary:
        raise DoAgentError("descreva o objetivo, tecnologias, fontes de dados ou entregáveis do projeto")
    registry = _load_discovery_profiles(snapshot)
    catalog = _load_yaml(snapshot.path / "catalog.yaml")
    proposals: list[dict[str, Any]] = []
    for profile in registry["capabilities"]:
        if not isinstance(profile, dict) or not profile.get("id") or not profile.get("agent"):
            raise DoAgentError("perfil de descoberta sem id ou agent")
        evidence = _intent_evidence(summary, profile.get("intent_terms", []))
        if not evidence:
            continue
        readiness, blockers = _profile_readiness(profile, catalog)
        proposals.append(
            {
                "capability_id": profile["id"],
                "label": profile.get("label", profile["id"]),
                "readiness": readiness,
                "blockers": blockers,
                "evidence": evidence,
                "requires_confirmation": True,
            }
        )
    gaps: list[dict[str, Any]] = []
    for gap in registry.get("known_gaps", []):
        if not isinstance(gap, dict) or not gap.get("id"):
            raise DoAgentError("lacuna de intenção sem id")
        evidence = _intent_evidence(summary, gap.get("intent_terms", []))
        if evidence:
            gaps.append(
                {
                    "id": gap["id"],
                    "label": gap.get("label", gap["id"]),
                    "status": "unavailable",
                    "message": gap.get("message", "não há capability governada disponível na plataforma"),
                    "evidence": evidence,
                }
            )
    proposals.sort(key=lambda item: item["capability_id"])
    gaps.sort(key=lambda item: item["id"])
    result: dict[str, Any] = {"intent": summary, "proposals": proposals, "gaps": gaps}
    if project is not None:
        result["project"] = str(project.resolve())
    return result


def discover_project(snapshot: PlatformSnapshot, project: Path) -> dict[str, Any]:
    """Inspect project signals using versioned profiles, without modifying files."""
    project = project.resolve()
    if not project.is_dir():
        raise DoAgentError(f"projeto inexistente: {project}")
    registry = _load_discovery_profiles(snapshot)
    catalog = _load_yaml(snapshot.path / "catalog.yaml")
    inventory = _project_inventory(project, registry)
    proposals: list[dict[str, Any]] = []
    for profile in registry["capabilities"]:
        if not isinstance(profile, dict) or not profile.get("id") or not profile.get("agent"):
            raise DoAgentError("perfil de descoberta sem id ou agent")
        score, evidence = _profile_evidence(profile, inventory)
        minimum_score = int(profile.get("minimum_score", 1))
        if score < minimum_score:
            continue
        readiness, blockers = _profile_readiness(profile, catalog)
        proposals.append(
            {
                "capability_id": profile["id"],
                "label": profile.get("label", profile["id"]),
                "confidence": (
                    "high" if score >= int(profile.get("high_confidence_score", minimum_score + 2)) else "medium"
                ),
                "score": score,
                "readiness": readiness,
                "blockers": blockers,
                "evidence": evidence[:20],
                "requires_confirmation": True,
            }
        )
    proposals.sort(key=lambda item: (-item["score"], item["capability_id"]))
    return {"project": str(project), "proposals": proposals}


def _directory_digest(path: Path) -> str:
    digest = hashlib.sha256()
    for item in sorted((entry for entry in path.rglob("*") if entry.is_file()), key=lambda entry: str(entry)):
        digest.update(str(item.relative_to(path)).replace("\\", "/").encode("utf-8"))
        digest.update(item.read_bytes())
    return digest.hexdigest()


def _read_agent_text(agent_dir: Path, filename: str) -> str | None:
    path = agent_dir / filename
    if path.is_file():
        text = path.read_text(encoding="utf-8").strip()
        return text or None
    return None


def _agent_handoff_routes(agent: dict[str, Any], agent_dir: Path) -> list[dict[str, str]]:
    handoffs_path = agent_dir / "handoffs.yaml"
    if handoffs_path.is_file():
        handoffs = _load_yaml(handoffs_path)
        routes = handoffs.get("routes", []) if isinstance(handoffs, dict) else []
        parsed = [
            {"condition": str(route["condition"]), "to": str(route["to"])}
            for route in routes
            if isinstance(route, dict) and route.get("condition") and route.get("to")
        ]
        if parsed:
            return parsed
    handoff_targets = agent.get("handoff_targets", {})
    if isinstance(handoff_targets, dict):
        return [{"condition": str(condition), "to": str(target)} for condition, target in handoff_targets.items()]
    return []


def _agent_toml(agent: dict[str, Any], agent_dir: Path) -> str:
    """Render a Codex-compatible agent config while preserving the full contract as instructions."""
    instructions = _read_agent_text(agent_dir, "instructions.md")
    workflow = _read_agent_text(agent_dir, "workflow.md")
    if instructions or workflow:
        developer_instructions = "\n\n".join(part for part in (instructions, workflow) if part)
    else:
        responsibilities = "\n".join(f"- {item}" for item in agent.get("responsibilities", []))
        forbidden = "\n".join(f"- {item}" for item in agent.get("forbidden_responsibilities", []))
        developer_instructions = (
            f"Objetivo: {agent.get('objective', agent.get('description', ''))}\n\n"
            f"Responsabilidades:\n{responsibilities}\n\n"
            f"Limites:\n{forbidden}\n\n"
            "Respeite AGENTS.md, .ai/ e a precedência da plataforma. "
            "Não acesse PROD nem execute mudanças destrutivas sem aprovação humana."
        )

    tools = agent.get("tools", {}) if isinstance(agent.get("tools"), dict) else {}
    mcp = agent.get("mcp", {}) if isinstance(agent.get("mcp"), dict) else {}
    routes = _agent_handoff_routes(agent, agent_dir)
    contract = [
        "## Contrato operacional",
        "",
        f"required_inputs: {', '.join(str(item) for item in agent.get('required_inputs', [])) or 'none'}",
        f"required_outputs: {', '.join(str(item) for item in agent.get('required_outputs', [])) or 'none'}",
        f"quality_gates: {', '.join(str(item) for item in agent.get('quality_gates', [])) or 'none'}",
        f"human_approval_required: {str(bool(agent.get('human_approval_required', True))).lower()}",
        f"production_access: {str(bool(agent.get('production_access', False))).lower()}",
        f"owns_paths: {', '.join(str(item) for item in agent.get('owns_paths', [])) or 'none'}",
        f"read_only_paths: {', '.join(str(item) for item in agent.get('read_only_paths', [])) or 'none'}",
        f"forbidden_paths: {', '.join(str(item) for item in agent.get('forbidden_paths', [])) or 'none'}",
        f"allowed_tools: {', '.join(str(item) for item in tools.get('allowed', [])) or 'none'}",
        f"denied_tools: {', '.join(str(item) for item in tools.get('denied', [])) or 'none'}",
        f"allowed_mcp_servers: {', '.join(str(item) for item in mcp.get('allowed_servers', [])) or 'none'}",
        f"denied_mcp_servers: {', '.join(str(item) for item in mcp.get('denied_servers', [])) or 'none'}",
        "mcp_readiness: consulte .ai/resolved-context.yaml antes de alegar ausência de MCP ou solicitar "
        "instalação, configuração ou autenticação.",
        "cli_readiness: consulte cli_details em .ai/resolved-context.yaml antes de usar ou instalar CLIs Power BI.",
        "handoffs:",
        *(f"- {route['condition']} -> {route['to']}" for route in routes),
    ]
    developer_instructions = f"{developer_instructions}\n\n" + "\n".join(contract)
    lines = [
        f"name = {json.dumps(agent['id'], ensure_ascii=False)}",
        f"description = {json.dumps(agent.get('description', agent['id']), ensure_ascii=False)}",
        f"developer_instructions = {json.dumps(developer_instructions, ensure_ascii=False)}",
    ]
    return "\n".join(lines) + "\n"


def _configuration_env_prefix(server_id: str) -> str:
    return f"CLIENT_{server_id.replace('-', '_').upper()}"


def _materialize_selection(
    snapshot: PlatformSnapshot,
    *,
    project: Path,
    confirmation: dict[str, Any],
    capability_data: dict[str, Any],
    agents_data: dict[str, Any],
    mcp_data: dict[str, Any],
    catalog_agents: dict[str, dict[str, Any]],
    catalog_skills: dict[str, dict[str, Any]],
    capability_ids: list[str],
    agent_ids: list[str],
    skill_ids: list[str],
    mcp_ids: list[str],
) -> dict[str, Any]:
    """Materialize one validated selection without overwriting divergent local artifacts."""
    capability_ids = _unique(capability_ids)
    agent_ids = _unique(agent_ids)
    skill_ids = _unique(skill_ids)
    mcp_ids = _unique(mcp_ids)

    skill_targets: list[tuple[Path, Path]] = []
    for skill_id in skill_ids:
        source = snapshot.path / catalog_skills[skill_id]["path"]
        target = project / ".agents/skills" / skill_id
        if not source.is_dir():
            raise DoAgentError(f"diretório da skill ausente no snapshot: {skill_id}")
        if target.exists() and (not target.is_dir() or _directory_digest(source) != _directory_digest(target)):
            raise DoAgentError(f"skill local conflitante; composição não sobrescreveu: {target}")
        skill_targets.append((source, target))

    agent_targets: list[tuple[str, Path]] = []
    for agent_id in agent_ids:
        agent_dir = snapshot.path / catalog_agents[agent_id]["path"]
        source_manifest = agent_dir / "manifest.yaml"
        if not source_manifest.is_file():
            raise DoAgentError(f"manifesto do agente ausente no snapshot: {agent_id}")
        rendered = _agent_toml(_load_yaml(source_manifest), agent_dir)
        target = project / ".codex/agents" / f"{agent_id}.toml"
        if target.exists() and target.read_text(encoding="utf-8") != rendered:
            raise DoAgentError(f"agente local conflitante; composição não sobrescreveu: {target}")
        agent_targets.append((rendered, target))

    agents_data["enabled"] = _unique([*agents_data.get("enabled", []), *agent_ids])
    bindings = list(mcp_data.get("bindings", []))
    existing_bindings = {item.get("server"): item for item in bindings if isinstance(item, dict)}
    for server_id in mcp_ids:
        binding = existing_bindings.get(server_id)
        if binding is None:
            bindings.append(
                {
                    "server": server_id,
                    "enabled": True,
                    "configuration_env_prefix": _configuration_env_prefix(server_id),
                }
            )
        else:
            binding["enabled"] = True
    mcp_data["bindings"] = bindings

    created: list[str] = []
    preserved: list[str] = []
    ai_dir = project / ".ai"
    resolved_path = ai_dir / "resolved-context.yaml"
    config_paths = [ai_dir / name for name in ("capabilities.yaml", "agents.yaml", "mcp-bindings.yaml")]
    originals = {path: path.read_bytes() if path.exists() else None for path in [*config_paths, resolved_path]}
    created_paths: list[Path] = []
    created_dirs: set[Path] = set()
    try:
        for source, target in skill_targets:
            relative = target.relative_to(project).as_posix()
            if target.exists():
                preserved.append(relative)
                continue
            created_dirs.update(
                parent for parent in target.parents
                if parent != project and project in parent.parents and not parent.exists()
            )
            target.parent.mkdir(parents=True, exist_ok=True)
            created_paths.append(target)
            shutil.copytree(source, target)
            created.append(relative)
        for rendered, target in agent_targets:
            relative = target.relative_to(project).as_posix()
            if target.exists():
                preserved.append(relative)
                continue
            created_dirs.update(
                parent for parent in target.parents
                if parent != project and project in parent.parents and not parent.exists()
            )
            target.parent.mkdir(parents=True, exist_ok=True)
            created_paths.append(target)
            target.write_text(rendered, encoding="utf-8")
            created.append(relative)

        for path, value in zip(config_paths, (capability_data, agents_data, mcp_data), strict=True):
            _write_yaml(path, value)
        resolved_context = {
            "version": 1,
            "client_id": confirmation["client_id"],
            "environment": confirmation["environment"],
            "capabilities": capability_ids,
            "agents": agent_ids,
            "skills": skill_ids,
            "mcp_servers": mcp_ids,
            "mcp_details": _mcp_details(snapshot, project, mcp_ids),
            "cli_details": _cli_details(snapshot, capability_ids),
            "platform": {
                "repository": snapshot.repository,
                "ref": snapshot.ref,
                "commit": snapshot.commit,
            },
        }
        relative_resolved = resolved_path.relative_to(project).as_posix()
        if resolved_path.exists():
            preserved.append(relative_resolved)
        else:
            created.append(relative_resolved)
        _write_yaml(resolved_path, resolved_context)
    except Exception:
        for path, content in originals.items():
            if content is None:
                path.unlink(missing_ok=True)
            else:
                path.write_bytes(content)
        for path in reversed(created_paths):
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink(missing_ok=True)
        for path in sorted(created_dirs, key=lambda item: len(item.parts), reverse=True):
            if path.is_dir():
                path.rmdir()
        raise
    return {"resolved": resolved_context, "created": created, "preserved": preserved}


def _materialize_active_defaults(
    snapshot: PlatformSnapshot,
    *,
    project: Path,
    client_id: str,
    environment: str,
) -> dict[str, Any]:
    """Materialize capabilities explicitly active in the client template during bootstrap."""
    ai_dir = project / ".ai"
    capability_data = _load_yaml(ai_dir / "capabilities.yaml")
    agents_data = _load_yaml(ai_dir / "agents.yaml")
    mcp_data = _load_yaml(ai_dir / "mcp-bindings.yaml")
    catalog = _load_yaml(snapshot.path / "catalog.yaml")
    registry = _load_yaml(snapshot.path / "mcp/registry.yaml")
    catalog_agents = {item["id"]: item for item in catalog.get("agents", [])}
    catalog_skills = {item["id"]: item for item in catalog.get("skills", [])}
    registered_mcps = {item["id"]: item for item in registry.get("servers", [])}

    capability_ids: list[str] = []
    agent_ids: list[str] = []
    skill_ids: list[str] = []
    mcp_ids: list[str] = []
    for capability in capability_data.get("capabilities", []):
        if not isinstance(capability, dict) or capability.get("status") != "active":
            continue
        capability_id = str(capability.get("id", ""))
        if not capability_id:
            raise DoAgentError("capability ativa sem id no template")
        if environment not in capability.get("environments", []):
            raise DoAgentError(f"capability ativa {capability_id} indisponível em {environment.upper()}")
        agent_id = capability.get("agent")
        dependencies: list[str] = []
        allowed_mcps: set[str] = set()
        if agent_id:
            agent = catalog_agents.get(agent_id)
            if agent is None or agent.get("status") != "active":
                status = "não registrado" if agent is None else agent.get("status")
                raise DoAgentError(f"agente {agent_id} da capability ativa {capability_id} não está active: {status}")
            dependencies = list(agent.get("dependencies", []))
            allowed_mcps = set(agent.get("allowed_mcps", []))
            agent_ids.append(agent_id)
        selected_skills = _unique([*capability.get("skills", []), *dependencies])
        unavailable_skills = [
            item
            for item in selected_skills
            if item not in catalog_skills or catalog_skills[item].get("status") != "active"
        ]
        if unavailable_skills:
            raise DoAgentError(
                f"skills da capability ativa {capability_id} não estão active: {', '.join(unavailable_skills)}"
            )
        selected_skills = _resolve_skill_dependencies(selected_skills, catalog_skills, {"active"})
        configured_mcps = list(capability.get("mcp_servers", []))
        unavailable_mcps = [
            item
            for item in configured_mcps
            if item not in allowed_mcps
            or item not in registered_mcps
            or registered_mcps[item].get("status") != "active"
        ]
        if unavailable_mcps:
            raise DoAgentError(
                f"MCPs da capability ativa {capability_id} não estão disponíveis: {', '.join(unavailable_mcps)}"
            )
        capability_ids.append(capability_id)
        skill_ids.extend(selected_skills)
        mcp_ids.extend(configured_mcps)

    return _materialize_selection(
        snapshot,
        project=project,
        confirmation={"client_id": client_id, "environment": environment},
        capability_data=capability_data,
        agents_data=agents_data,
        mcp_data=mcp_data,
        catalog_agents=catalog_agents,
        catalog_skills=catalog_skills,
        capability_ids=capability_ids,
        agent_ids=agent_ids,
        skill_ids=skill_ids,
        mcp_ids=mcp_ids,
    )


def compose_project(
    snapshot: PlatformSnapshot,
    *,
    project: Path,
    confirmed_client: str,
    environment: str,
    capability_ids: list[str],
) -> dict[str, Any]:
    """Activate confirmed detected capabilities and materialize their local Codex context."""
    project = project.resolve()
    requested = _unique([item.strip() for item in capability_ids])
    if not requested:
        raise DoAgentError("confirme ao menos uma capability para compor o projeto")
    validated = validate_project(
        snapshot,
        project=project,
        confirmed_client=confirmed_client,
        environment=environment,
    )
    discovered = discover_project(snapshot, project)
    proposals = {item["capability_id"]: item for item in discovered["proposals"]}
    intent_plan: dict[str, Any] | None = None
    intent_path = project / ".ai/project-intent.yaml"
    if intent_path.is_file():
        intent_data = _load_yaml(intent_path)
        if intent_data.get("version") != 1 or not isinstance(intent_data.get("summary"), str):
            raise DoAgentError(f"intenção do projeto inválida: {intent_path}")
        intent_plan = plan_project_intent(snapshot, intent_data["summary"], project)
        for proposal in intent_plan["proposals"]:
            proposals.setdefault(proposal["capability_id"], proposal)
    proposed_ids = set(proposals)
    undetected = [item for item in requested if item not in proposed_ids]
    if undetected:
        raise DoAgentError(
            "capability confirmada sem evidência detectada ou intenção registrada: "
            f"{', '.join(undetected)}"
        )

    ai_dir = project / ".ai"
    capability_data = _load_yaml(ai_dir / "capabilities.yaml")
    agents_data = _load_yaml(ai_dir / "agents.yaml")
    mcp_data = _load_yaml(ai_dir / "mcp-bindings.yaml")
    catalog = _load_yaml(snapshot.path / "catalog.yaml")
    registry = _load_yaml(snapshot.path / "mcp/registry.yaml")
    catalog_agents = {item["id"]: item for item in catalog.get("agents", [])}
    catalog_skills = {item["id"]: item for item in catalog.get("skills", [])}
    registered_mcps = {item["id"]: item for item in registry.get("servers", [])}
    profiles = {
        item["id"]: item
        for item in _load_discovery_profiles(snapshot).get("capabilities", [])
        if isinstance(item, dict) and item.get("id")
    }
    configured_capabilities = {
        item["id"]: item for item in capability_data.get("capabilities", []) if isinstance(item, dict)
    }

    selected_agents: list[str] = []
    selected_skills: list[str] = []
    selected_mcps: list[str] = []
    for capability_id in requested:
        proposal = proposals[capability_id]
        if proposal["readiness"] != "ready":
            blockers = "; ".join(proposal["blockers"])
            raise DoAgentError(f"capability {capability_id} detectada, mas ainda {proposal['readiness']}: {blockers}")
        profile = profiles[capability_id]
        capability = configured_capabilities.get(capability_id)
        if capability is None:
            capability = {
                "id": capability_id,
                "label": profile.get("label", capability_id),
                "status": "planned",
                "environments": profile.get("environments", ["local", "dev", "hml"]),
                "agent": profile["agent"],
                "skills": [],
                "mcp_servers": [],
                "notes": "Proposta pelo adaptador de descoberta da plataforma.",
            }
            capability_data.setdefault("capabilities", []).append(capability)
            configured_capabilities[capability_id] = capability
        if environment not in capability.get("environments", []):
            raise DoAgentError(f"capability {capability_id} indisponível em {environment.upper()}")
        agent_id = profile["agent"]
        if not agent_id or agent_id not in catalog_agents:
            raise DoAgentError(f"agente da capability {capability_id} não registrado")
        agent = catalog_agents[agent_id]
        if agent.get("status") not in READY_STATUSES:
            raise DoAgentError(f"agente {agent_id} não está disponível: {agent.get('status')}")
        skill_ids = _resolve_skill_dependencies(
            _unique([*capability.get("skills", []), *agent.get("dependencies", [])]),
            catalog_skills, READY_STATUSES,
        )
        preferred_mcps = profile.get("mcp_preferences") or capability.get("mcp_servers", [])
        allowed_mcps = set(agent.get("allowed_mcps", []))
        mcp_ids = [
            item
            for item in preferred_mcps
            if item in allowed_mcps
            and item in registered_mcps
            and registered_mcps[item].get("status") == "active"
        ]

        capability["status"] = "active"
        capability["agent"] = agent_id
        capability["skills"] = skill_ids
        capability["mcp_servers"] = mcp_ids
        capability["notes"] = "Ativada após descoberta do projeto e confirmação humana explícita."
        selected_agents.append(agent_id)
        selected_skills.extend(skill_ids)
        selected_mcps.extend(mcp_ids)

    materialized = _materialize_selection(
        snapshot,
        project=project,
        confirmation=validated["confirmation"],
        capability_data=capability_data,
        agents_data=agents_data,
        mcp_data=mcp_data,
        catalog_agents=catalog_agents,
        catalog_skills=catalog_skills,
        capability_ids=requested,
        agent_ids=selected_agents,
        skill_ids=selected_skills,
        mcp_ids=selected_mcps,
    )
    mcp_ids = _unique(selected_mcps)
    return {
        "project": str(project),
        "confirmation": validated["confirmation"],
        "discovery": discovered,
        "intent": intent_plan,
        **materialized,
        "new_task_required": True,
    }


def bootstrap_project(
    snapshot: PlatformSnapshot,
    *,
    project: Path,
    mode: str,
    client_id: str,
    display_name: str,
    environment: str,
    confirmed_client: str,
    owner: str = "platform-owner",
    intent: str | None = None,
) -> dict[str, Any]:
    """Create .ai from the selected platform without overwriting project files."""
    if mode not in {"init", "adopt"}:
        raise DoAgentError(f"modo inválido: {mode}")
    if not client_id.strip() or not display_name.strip():
        raise DoAgentError("cliente e nome de exibição são obrigatórios")
    owner = owner.strip()
    if owner.lower() in INVALID_OWNER_VALUES:
        raise DoAgentError("owner explícito e válido é obrigatório")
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

    intent_plan = plan_project_intent(snapshot, intent, project) if intent and intent.strip() else None

    source_ai = snapshot.path / "templates/client-project/.ai"
    if not source_ai.is_dir():
        raise DoAgentError("template .ai ausente no snapshot da plataforma")
    project.mkdir(parents=True, exist_ok=True)
    temporary_ai = project / ".do-agent-ai.tmp"
    if temporary_ai.exists():
        raise DoAgentError(f"bootstrap incompleto anterior encontrado: {temporary_ai}")

    try:
        shutil.copytree(source_ai, temporary_ai)
        catalog = _load_yaml(snapshot.path / "catalog.yaml")
        platform_version = catalog.get("version")
        if not isinstance(platform_version, str) or not platform_version:
            raise DoAgentError("versão ausente no catálogo do snapshot da plataforma")
        project_config = _load_yaml(temporary_ai / "project.yaml")
        project_config.update(
            client_id=client_id.strip(),
            display_name=display_name.strip(),
            owner=owner,
            environment=environment,
        )
        _write_yaml(temporary_ai / "project.yaml", project_config)

        platform_config = _load_yaml(temporary_ai / "agent-platform.yaml")
        platform_config.update(
            version=platform_version,
            repository=snapshot.repository,
            ref=snapshot.ref,
            commit=snapshot.commit,
        )
        _write_yaml(temporary_ai / "agent-platform.yaml", platform_config)

        capability_config = _load_yaml(temporary_ai / "capabilities.yaml")
        capability_config["capabilities"] = [
            capability
            for capability in capability_config.get("capabilities", [])
            if isinstance(capability, dict) and capability.get("status") == "active"
        ]
        _write_yaml(temporary_ai / "capabilities.yaml", capability_config)
        if intent_plan is not None:
            _write_yaml(
                temporary_ai / "project-intent.yaml",
                {
                    "version": 1,
                    "summary": intent_plan["intent"],
                    "proposed_capabilities": [item["capability_id"] for item in intent_plan["proposals"]],
                    "known_gaps": [item["id"] for item in intent_plan["gaps"]],
                    "platform": platform_config,
                },
            )
        temporary_ai.rename(project / ".ai")
    except Exception:
        if temporary_ai.exists():
            shutil.rmtree(temporary_ai)
        raise

    created = [".ai"]
    preserved: list[str] = []
    agents_path = project / "AGENTS.md"
    created_agents_file = False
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
        created_agents_file = True

    try:
        materialized = _materialize_active_defaults(
            snapshot,
            project=project,
            client_id=client_id.strip(),
            environment=environment,
        )
    except Exception:
        shutil.rmtree(project / ".ai")
        if created_agents_file:
            agents_path.unlink()
        raise
    created.extend(materialized["created"])
    preserved.extend(materialized["preserved"])

    return {
        "mode": mode,
        "project": str(project),
        "created": created,
        "preserved": preserved,
        "resolved": materialized["resolved"],
        "intent": intent_plan,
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


def _ci_path(root: Path, value: str) -> Path:
    """Accept only plain paths inside the selected root, including on Windows."""
    if not isinstance(value, str) or not value or "\\" in value or re.match(r"^[A-Za-z]:", value):
        raise DoAgentError("caminho de CI inválido")
    parts = value.split("/")
    if any(part in {"", ".", ".."} for part in parts):
        raise DoAgentError("caminho de CI inválido")
    path = root
    for part in parts:
        path = path / part
        if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
            raise DoAgentError("caminho de CI atravessa link ou junction")
    if not path.resolve().is_relative_to(root.resolve()):
        raise DoAgentError("caminho de CI sai da raiz permitida")
    return path


def ci_project(
    snapshot: PlatformSnapshot,
    *,
    project: Path,
    confirmed_client: str,
    environment: str,
    profile_id: str,
    approved_profile_id: str | None = None,
    expected_commit: str | None = None,
) -> dict[str, Any]:
    """Plan or apply a snapshot CI profile without replacing project files."""
    if environment.lower().strip() == "prod":
        raise DoAgentError("CI não pode modificar PROD")
    project = project.resolve()
    validate_project(snapshot, project=project, confirmed_client=confirmed_client, environment=environment)
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", profile_id):
        raise DoAgentError("ID de perfil de CI inválido")
    if approved_profile_id is not None and approved_profile_id != profile_id:
        raise DoAgentError("--approve-profile deve repetir exatamente --profile")
    if approved_profile_id is not None and expected_commit != snapshot.commit:
        raise DoAgentError("--expected-commit deve repetir o commit do snapshot apresentado no plano")
    evidence: list[dict[str, Any]] = []
    if profile_id == "power-bi":
        proposals = discover_project(snapshot, project)["proposals"]
        evidence = [item for proposal in proposals if proposal["capability_id"] in {"power-bi", "power-bi-report"}
                    for item in proposal["evidence"]]
        if not evidence:
            raise DoAgentError("perfil power-bi exige evidência Power BI no projeto")
    if profile_id == "fabric":
        inventory = _project_inventory(project, _load_discovery_profiles(snapshot))
        evidence = [{"kind": "file", "path": path, "signal": ".platform"}
                    for path, name, _suffix in inventory["files"] if name == ".platform"]
        if not evidence:
            raise DoAgentError("perfil fabric exige evidência .platform no projeto")
    if profile_id == "databricks":
        inventory = _project_inventory(project, _load_discovery_profiles(snapshot))
        evidence = [{"kind": "file", "path": path, "signal": "databricks.yml"}
                    for path, _name, _suffix in inventory["files"] if path == "databricks.yml"]
        if not evidence:
            raise DoAgentError("perfil databricks exige evidência databricks.yml na raiz do projeto")
    profile_root = _ci_path(snapshot.path.resolve(), f"ci-profiles/{profile_id}")
    manifest = _load_yaml(_ci_path(profile_root, "manifest.yaml"))
    files = manifest.get("files")
    if manifest.get("id") != profile_id or not isinstance(files, list) or not files:
        raise DoAgentError("manifesto do perfil de CI inválido")
    try:
        permissions = _load_yaml(project / ".ai/permissions.yaml")
    except (OSError, yaml.YAMLError, DoAgentError) as exc:
        raise DoAgentError("permissions.yaml ausente ou inválido") from exc
    if permissions.get("default") != "deny":
        raise DoAgentError("permissions.yaml exige default: deny")
    read = permissions.get("read", [])
    write = permissions.get("write", [])
    never_access = permissions.get("never_access", [])
    never = permissions.get("never_modify", [])
    if not all(isinstance(group, list) and all(isinstance(item, str) for item in group)
               for group in (read, write, never_access, never)):
        raise DoAgentError("permissions.yaml inválido")

    planned: list[str] = []
    preserved: list[str] = []
    conflicts: list[str] = []
    blocked: list[dict[str, Any]] = []
    file_details: list[dict[str, str]] = []
    pending: list[tuple[Path, bytes]] = []
    seen: set[str] = set()
    for item in files:
        if not isinstance(item, dict) or set(item) != {"source", "target"}:
            raise DoAgentError("entrada de arquivo de CI inválida")
        source_name = item["source"]
        target_name = item["target"]
        source = _ci_path(profile_root, source_name)
        target = _ci_path(project, target_name)
        if target_name.casefold() in seen:
            raise DoAgentError("alvo de CI duplicado")
        seen.add(target_name.casefold())
        if not source.is_file():
            raise DoAgentError(f"fonte de CI ausente: {source_name}")
        content = source.read_bytes()
        detail = {"source": source_name, "target": target_name, "sha256": hashlib.sha256(content).hexdigest()}
        file_details.append(detail)
        missing = []
        if any(fnmatch.fnmatchcase(target_name, pattern) for pattern in never_access):
            missing.append("never_access")
        if any(fnmatch.fnmatchcase(target_name, pattern) for pattern in never):
            missing.append("never_modify")
        if not any(fnmatch.fnmatchcase(target_name, pattern) for pattern in read):
            missing.append("read")
        if not any(fnmatch.fnmatchcase(target_name, pattern) for pattern in write):
            missing.append("write")
        if missing:
            blocked.append({"target": target_name, "reason": missing})
            detail["status"] = "permission-required"
            if "read" in missing or "never_access" in missing or "never_modify" in missing:
                continue
        if target.exists():
            if not target.is_file():
                conflicts.append(target_name)
            else:
                existing = target.read_bytes()
                detail["existing_sha256"] = hashlib.sha256(existing).hexdigest()
                if existing == content:
                    preserved.append(target_name)
                else:
                    conflicts.append(target_name)
        elif any(
            parent.exists() and not parent.is_dir()
            for parent in target.parents
            if parent != project and project in parent.parents
        ):
            conflicts.append(target_name)
        else:
            planned.append(target_name)
            pending.append((target, content))

    result: dict[str, Any] = {
        "profile": profile_id,
        "snapshot_commit": snapshot.commit,
        "evidence": evidence,
        "planned": planned,
        "created": [],
        "preserved": preserved,
        "conflicts": conflicts,
        "blocked": blocked,
        "files": file_details,
        "status": "permission-required" if blocked else "conflict" if conflicts else "planned",
    }
    if approved_profile_id is not None and blocked:
        raise DoAgentError("permissões de CI insuficientes: " + ", ".join(
            f"{item['target']} ({'/'.join(item['reason'])})" for item in blocked
        ))
    if approved_profile_id is not None and conflicts:
        raise DoAgentError("conflitos de CI impedem aplicação: " + ", ".join(conflicts))
    if approved_profile_id is not None and not conflicts:
        try:
            for target, content in pending:
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as output:
                    result["created"].append(target.relative_to(project).as_posix())
                    output.write(content)
            result["status"] = "applied"
        except OSError as exc:
            raise DoAgentError(f"falha ao aplicar CI; arquivos criados: {result['created']}") from exc
    return result



_DOCUMENTATION_MODELS = {
    'arquitetura.md': 'docs/arquitetura.md',
    'fontes-dados.md': 'docs/fontes-dados.md',
    'implantacao.md': 'docs/implantacao.md',
    **{name + '.md': 'powerbi/modelos/' + name + '.md' for name in (
        'contexto-negocio', 'dicionario-dados', 'dicionario-medidas', 'avaliacao'
    )},
}
_DOCUMENTATION_REPOSITORY = 'https://github.com/Do-Analytics-Consulting/Do-Analytics.git'


def documentation_project(
    snapshot: PlatformSnapshot,
    *,
    project: Path,
    confirmed_client: str,
    environment: str,
    destination: str = 'docs',
    apply: bool = False,
    expected_commit: str | None = None,
) -> dict[str, Any]:
    """Deliver pinned official models without replacing any project document."""
    if environment.lower().strip() == 'prod':
        raise DoAgentError('documentação não pode modificar PROD')
    if apply and expected_commit != snapshot.commit:
        raise DoAgentError('--expected-commit deve repetir o commit do snapshot apresentado no plano')
    project = project.resolve()
    _ci_path(project, destination)
    forbidden = {'.ai', '.git', '.agents', '.codex', '.claude', '.github', 'secrets'}
    if any(part.casefold() in forbidden or part.casefold().startswith('.env')
           or not re.fullmatch(r'[\w .-]+', part) or part.endswith((' ', '.'))
           for part in destination.split('/')):
        raise DoAgentError('destino de documentação protegido ou inválido')
    for name in ('permissions.yaml', 'project.yaml', 'capabilities.yaml', 'agents.yaml', 'mcp-bindings.yaml'):
        _ci_path(project, '.ai/' + name)
    try:
        permissions = _load_yaml(project / '.ai/permissions.yaml')
    except (OSError, yaml.YAMLError) as exc:
        raise DoAgentError('permissions.yaml ausente ou inválido') from exc
    groups = [permissions.get(key, []) for key in ('read', 'write', 'never_access', 'never_modify')]
    if permissions.get('default') != 'deny' or not all(
        isinstance(group, list) and all(isinstance(item, str) for item in group) for group in groups
    ):
        raise DoAgentError('permissions.yaml exige default: deny e listas de caminhos')
    read, write, never_access, never_modify = groups

    def denied(name: str) -> list[str]:
        def matches(patterns: list[str], *, ancestors: bool = False) -> bool:
            names = [name]
            if ancestors:
                names += [parent.as_posix() for parent in Path(name).parents if parent.as_posix() != '.']
            return any(fnmatch.fnmatchcase(candidate.casefold(), pattern.casefold())
                       for candidate in names for pattern in patterns)
        return [key for key, denied_value in (
            ('read', not matches(read)), ('write', not matches(write)),
            ('never_access', matches(never_access, ancestors=True)),
            ('never_modify', matches(never_modify, ancestors=True)),
        ) if denied_value]

    root = _ci_path(snapshot.path.resolve(), 'templates/project-documentation')
    try:
        manifest = _load_yaml(_ci_path(root, 'manifest.yaml'))
    except (OSError, yaml.YAMLError) as exc:
        raise DoAgentError('manifesto documental inválido') from exc
    source = manifest.get('source')
    if (manifest.get('id') != 'project-documentation' or manifest.get('status') != 'active'
        or not isinstance(source, dict) or set(source) != {'repository', 'ref', 'commit'}
        or source.get('repository') != _DOCUMENTATION_REPOSITORY
        or not isinstance(source.get('commit'), str) or not re.fullmatch(r'[0-9a-f]{40}', source['commit'])
        or source.get('ref') != source['commit']):
        raise DoAgentError('origem documental exige repositório oficial e commit imutável')
    context_blocked = []
    for name in ('project.yaml', 'capabilities.yaml', 'agents.yaml', 'mcp-bindings.yaml'):
        target_name = '.ai/' + name
        _ci_path(project, target_name)
        reasons = [reason for reason in denied(target_name) if reason in {'read', 'never_access'}]
        if reasons:
            context_blocked.append({'target': target_name, 'reason': reasons})
    if not context_blocked:
        capabilities = _load_yaml(project / '.ai/capabilities.yaml').get('capabilities', [])
        if isinstance(capabilities, list) and any(isinstance(item, dict) and item.get('id') == 'brand'
                                                 and item.get('status') == 'active' for item in capabilities):
            brand_name = '.ai/brand/brand.yaml'
            _ci_path(project, brand_name)
            reasons = [reason for reason in denied(brand_name) if reason in {'read', 'never_access'}]
            if reasons:
                context_blocked.append({'target': brand_name, 'reason': reasons})
    if context_blocked:
        if apply:
            raise DoAgentError('permissões insuficientes para ler contexto do cliente')
        return {
            'source': source, 'snapshot_commit': snapshot.commit, 'destination': destination,
            'planned': [], 'created': [], 'preserved': [], 'review_required': [],
            'blocked': context_blocked, 'conflicts': [], 'files': [], 'status': 'permission-required',
        }
    context = validate_project(snapshot, project=project, confirmed_client=confirmed_client, environment=environment)
    active = {item['id'] for item in context['capabilities'] if item['status'] == 'active'}
    entries = manifest.get('files')
    if not isinstance(entries, list) or len(entries) != len(_DOCUMENTATION_MODELS):
        raise DoAgentError('manifesto deve conter os sete modelos aprovados')
    selected: list[tuple[str, bytes, dict[str, Any]]] = []
    seen: set[str] = set()
    for item in entries:
        if not isinstance(item, dict) or set(item) != {'source', 'path', 'target', 'sha256', 'capabilities'}:
            raise DoAgentError('entrada documental inválida')
        name = item['target']
        if (not isinstance(name, str) or name not in _DOCUMENTATION_MODELS or name.casefold() in seen
            or item['source'] != _DOCUMENTATION_MODELS[name] or item['path'] != 'files/' + name):
            raise DoAgentError('modelo documental não aprovado ou duplicado')
        seen.add(name.casefold())
        expected_caps = [] if item['source'].startswith('docs/') else ['power-bi', 'power-bi-report']
        if item['capabilities'] != expected_caps:
            raise DoAgentError('seleção documental por capability inválida')
        path = _ci_path(root, item['path'])
        if not path.is_file():
            raise DoAgentError('modelo documental ausente')
        content = path.read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        if item['sha256'] != digest:
            raise DoAgentError('SHA-256 documental divergente')
        if not expected_caps or active.intersection(expected_caps):
            target_name = destination + '/' + name
            selected.append((target_name, content, {
                'target': target_name, 'source': {**source, 'path': item['source']}, 'sha256': digest,
            }))

    receipt_name = '.ai/documentation.yaml'
    receipt_path = _ci_path(project, receipt_name)
    result: dict[str, Any] = {
        'source': source, 'snapshot_commit': snapshot.commit, 'destination': destination,
        'planned': [], 'created': [], 'preserved': [], 'review_required': [],
        'blocked': [], 'conflicts': [], 'files': [], 'status': 'planned',
    }
    pending: list[tuple[str, bytes, dict[str, Any]]] = []
    # Check every target and receipt before reading existing documentation.
    staging_name = '.ai/documentation.yaml.pending'
    names = [name for name, _, _ in selected] + [receipt_name]
    for name in names:
        _ci_path(project, name)
        reasons = denied(name)
        if reasons:
            result['blocked'].append({'target': name, 'reason': reasons})
    if result['blocked']:
        result['status'] = 'permission-required'
        if apply:
            raise DoAgentError('permissões documentais insuficientes')
        return result
    old_receipt: bytes | None = None
    receipt: dict[str, Any] = {'files': []}
    if receipt_path.exists():
        if not receipt_path.is_file():
            result['conflicts'].append(receipt_name)
        else:
            old_receipt = receipt_path.read_bytes()
            try:
                receipt = yaml.safe_load(old_receipt)
            except yaml.YAMLError as exc:
                raise DoAgentError('recibo documental inválido') from exc
            if not isinstance(receipt, dict) or not isinstance(receipt.get('files'), list):
                raise DoAgentError('recibo documental inválido')
            recorded_targets: set[str] = set()
            for entry in receipt['files']:
                if (not isinstance(entry, dict) or set(entry) != {'target', 'source', 'sha256'}
                    or not isinstance(entry.get('target'), str) or not isinstance(entry.get('sha256'), str)
                    or not re.fullmatch(r'[0-9a-f]{64}', entry['sha256'])):
                    raise DoAgentError('recibo documental inválido')
                origin = entry['source']
                if (not isinstance(origin, dict) or set(origin) != {'repository', 'ref', 'commit', 'path'}
                    or origin.get('repository') != _DOCUMENTATION_REPOSITORY
                    or not isinstance(origin.get('commit'), str)
                    or not re.fullmatch(r'[0-9a-f]{40}', origin['commit'])
                    or origin.get('ref') != origin['commit']
                    or origin.get('path') not in _DOCUMENTATION_MODELS.values()):
                    raise DoAgentError('origem no recibo documental inválida')
                target_name = entry['target']
                _ci_path(project, target_name)
                if target_name.casefold() in recorded_targets or target_name.casefold() == receipt_name:
                    raise DoAgentError('alvo duplicado ou protegido no recibo documental')
                recorded_targets.add(target_name.casefold())
    for name, content, detail in selected:
        target = _ci_path(project, name)
        result['files'].append(detail.copy())
        if target.exists():
            if not target.is_file():
                result['conflicts'].append(name)
            else:
                result['preserved'].append(name)
                if target.read_bytes() != content:
                    result['review_required'].append(name)
        elif any(parent.exists() and not parent.is_dir() for parent in target.parents
                 if parent != project and project in parent.parents):
            result['conflicts'].append(name)
        elif any(entry['target'].casefold() == name.casefold() for entry in receipt['files']):
            # A deleted tracked document needs review, never new provenance.
            result['conflicts'].append(name)
        else:
            result['planned'].append(name)
            pending.append((name, content, detail))
    if pending:
        staging_path = _ci_path(project, staging_name)
        if staging_path.exists():
            result['conflicts'].append(staging_name)
        reasons = denied(staging_name)
        if reasons:
            result['blocked'].append({'target': staging_name, 'reason': reasons})
            result['status'] = 'permission-required'
            if apply:
                raise DoAgentError('permissões documentais insuficientes para recibo temporário')
            return result
    if result['conflicts']:
        result['status'] = 'conflict'
        if apply:
            raise DoAgentError('conflitos documentais impedem aplicação')
        return result
    if not apply:
        return result
    created: list[Path] = []
    directories: list[Path] = []
    staging: Path | None = None
    try:
        for name, content, _ in pending:
            target = _ci_path(project, name)
            missing = [parent for parent in target.parents if parent != project and project in parent.parents
                       and not parent.exists()]
            for parent in reversed(missing):
                parent.mkdir()
                directories.append(parent)
            with target.open('xb') as output:
                created.append(target)
                output.write(content)
        if pending:
            updated = {**receipt, 'files': receipt['files'] + [detail for _, _, detail in pending]}
            staging_path = _ci_path(project, staging_name)
            with staging_path.open('xb') as output:
                staging = staging_path
                output.write(yaml.safe_dump(updated, sort_keys=False, allow_unicode=True).encode('utf-8'))
            _ci_path(project, receipt_name)
            current = receipt_path.read_bytes() if receipt_path.exists() else None
            if current != old_receipt:
                raise DoAgentError('recibo documental mudou durante a aplicação')
            if old_receipt is None:
                with receipt_path.open('xb') as output:
                    created.append(receipt_path)
                    output.write(staging.read_bytes())
            else:
                os.replace(staging, receipt_path)
        result['created'] = [name for name, _, _ in pending]
        result['status'] = 'applied'
    except (OSError, DoAgentError) as exc:
        for path in reversed(created):
            path.unlink()
        for path in reversed(directories):
            try:
                path.rmdir()
            except OSError:
                pass  # A concurrent writer may have populated this new directory.
        raise DoAgentError('falha ao aplicar documentação; arquivos novos revertidos') from exc
    finally:
        if staging is not None and staging.exists():
            staging.unlink()
    return result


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
    task_plan = plan_project_intent(snapshot, task, project)
    gaps = task_plan.get("gaps", [])
    if gaps:
        gap_ids = ", ".join(str(gap.get("id", "desconhecida")) for gap in gaps)
        raise DoAgentError(f"tarefa exige capability indisponível na plataforma: {gap_ids}")
    task_capability_ids = {
        str(proposal.get("capability_id"))
        for proposal in task_plan.get("proposals", [])
        if proposal.get("capability_id")
    }
    missing_task_capabilities = sorted(task_capability_ids - set(requested))
    if missing_task_capabilities:
        raise DoAgentError(
            "tarefa requer capability não selecionada: " + ", ".join(missing_task_capabilities)
        )
    available = {item["id"]: item for item in validated["capabilities"]}
    catalog = _load_yaml(snapshot.path / "catalog.yaml")
    catalog_skills = {item["id"]: item for item in catalog.get("skills", [])}
    selected: list[dict[str, Any]] = []
    for capability_id in requested:
        capability = available.get(capability_id)
        if capability is None:
            raise DoAgentError(f"capability não configurada: {capability_id}")
        if capability["status"] != "active":
            raise DoAgentError(f"capability {capability_id} não está ativa: {capability['status_label']}")
        _resolve_skill_dependencies(capability.get("skills", []), catalog_skills, READY_STATUSES)
        selected.append(capability)

    mcp_ids = _unique([server for item in selected for server in item["mcp_servers"]])

    return {
        "task": task.strip(),
        "project": validated["confirmation"],
        "platform": validated["platform"],
        "capabilities": selected,
        "agents": _unique([item["agent"] for item in selected if item["agent"]]),
        "skills": _unique([skill for item in selected for skill in item["skills"]]),
        "mcp_servers": mcp_ids,
        "mcp_details": _mcp_details(snapshot, project.resolve(), mcp_ids),
        "cli_details": _cli_details(snapshot, requested),
    }


def _mcp_installation_plan(
    snapshot: PlatformSnapshot, *, project: Path, server_id: str
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Return a safe, non-sensitive plan for one catalogued MCP installer."""
    registry = _load_yaml(snapshot.path / "mcp/registry.yaml")
    servers = {item.get("id"): item for item in registry.get("servers", []) if isinstance(item, dict)}
    server = servers.get(server_id)
    if not isinstance(server, dict) or server.get("status") not in READY_STATUSES:
        raise DoAgentError(f"MCP não instalável ou inativo: {server_id}")
    if server.get("transport") != "local":
        raise DoAgentError(f"MCP remoto não é instalado por este runtime: {server_id}")
    readiness = server.get("readiness")
    preparation = readiness.get("preparation") if isinstance(readiness, dict) else None
    if not isinstance(preparation, dict):
        preparation = {}
    installation = preparation.get("installation")
    if not isinstance(installation, dict):
        installation = {}
    if preparation.get("mode") != "managed-local-kit" or not installation:
        raise DoAgentError(f"MCP sem instalador governado: {server_id}")
    repository = str(installation.get("repository", ""))
    commit = str(installation.get("commit", ""))
    kit = str(preparation.get("kit", ""))
    entrypoint = str(installation.get("entrypoint", ""))
    scope = str(installation.get("scope", ""))
    if repository != MCP_KITS_REPOSITORY or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise DoAgentError(f"fonte de instalação inválida para {server_id}")
    if not kit or Path(kit).name != kit or not entrypoint or Path(entrypoint).name != entrypoint:
        raise DoAgentError(f"kit ou entrypoint inválido para {server_id}")
    if scope not in {"global", "project"}:
        raise DoAgentError(f"escopo de instalação inválido para {server_id}")
    authentication = readiness.get("authentication") if isinstance(readiness, dict) else None
    if not isinstance(authentication, dict):
        authentication = {}
    plan = {
        "server": server_id,
        "kit": kit,
        "scope": scope,
        "source": {"repository": repository, "commit": commit},
        "entrypoint": entrypoint,
        "effects": (
            "altera configurações MCP dos clientes instalados nesta máquina"
            if scope == "global"
            else "adiciona o kit e a configuração MCP na raiz do projeto"
        ),
        "authentication": authentication.get("type"),
    }
    return plan, installation


def _fetch_mcp_kit(installation: dict[str, Any], destination: Path) -> Path:
    """Fetch exactly the catalogue-pinned kit source into an isolated directory."""
    repository = str(installation["repository"])
    commit = str(installation["commit"])
    destination.mkdir(parents=True, exist_ok=False)
    _run_git(["init"], destination)
    _run_git(["config", "core.longpaths", "true"], destination)
    _run_git(["remote", "add", "origin", repository], destination)
    _run_git(["fetch", "--depth", "1", "origin", commit], destination)
    _run_git(["checkout", "--detach", "--force", "FETCH_HEAD"], destination)
    if _run_git(["rev-parse", "HEAD"], destination) != commit:
        raise DoAgentError("o kit baixado não corresponde ao commit aprovado")
    return destination


def _record_mcp_installation(project: Path, plan: dict[str, Any]) -> None:
    path = project / ".ai/mcp-installations.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    data: dict[str, Any] = _load_yaml(path) if path.is_file() else {"version": 1, "installations": []}
    rows = [
        row
        for row in data.get("installations", [])
        if isinstance(row, dict) and row.get("server") != plan["server"]
    ]
    rows.append({
        "server": plan["server"], "kit": plan["kit"], "scope": plan["scope"],
        "repository": plan["source"]["repository"], "commit": plan["source"]["commit"],
        "entrypoint": plan["entrypoint"],
    })
    _write_yaml(path, {"version": 1, "installations": rows})


def _refresh_resolved_mcp_details(snapshot: PlatformSnapshot, project: Path) -> list[dict[str, Any]] | None:
    """Refresh MCP readiness from effective configuration, never from a receipt."""
    path = project / ".ai/resolved-context.yaml"
    if not path.is_file():
        return None
    context = _load_yaml(path)
    server_ids = context.get("mcp_servers", [])
    if not isinstance(server_ids, list) or not all(isinstance(item, str) for item in server_ids):
        raise DoAgentError(f"contexto MCP inválido: {path}")
    details = _mcp_details(snapshot, project, server_ids)
    context["mcp_details"] = details
    _write_yaml(path, context)
    return details


def _cli_installation_plan(snapshot: PlatformSnapshot, tool_id: str) -> tuple[dict[str, Any], dict[str, Any]]:
    """Accept only the two reviewed package identities and official registries."""
    allowed = {
        "pbi-cli": (
            "pbi", ("power-bi", "power-bi-report"), "pbi-cli-tool", "uv-tool",
            "https://pypi.org/simple", "https://github.com/MinaSaad1/pbi-cli", "user",
        ),
        "powerbi-desktop-bridge": (
            "powerbi-desktop", ("power-bi-report",), "@microsoft/powerbi-desktop-bridge-cli",
            "npm-global", "https://registry.npmjs.org", "https://github.com/microsoft/skills-for-fabric",
            "global",
        ),
    }
    tool = next((item for item in _cli_catalog(snapshot) if item.get("id") == tool_id), None)
    if not isinstance(tool, dict) or tool_id not in allowed:
        raise DoAgentError(f"CLI não instalável: {tool_id}")
    capabilities = tool.get("capabilities")
    identity = (
        tool.get("command"), tuple(capabilities) if isinstance(capabilities, list) else None,
        tool.get("package"), tool.get("manager"), tool.get("registry"),
        tool.get("project"), tool.get("scope"),
    )
    if (
        identity != allowed[tool_id]
        or not re.fullmatch(r"\d+\.\d+\.\d+", str(tool.get("version", "")))
    ):
        raise DoAgentError(f"origem ou versão inválida para {tool_id}")
    plan = {
        "tool": tool_id, "package": tool["package"], "version": tool["version"],
        "manager": tool["manager"], "registry": tool["registry"],
        "project": tool["project"], "scope": tool["scope"],
        "effects": "instala um executável fora do projeto, acessível às sessões locais",
    }
    return plan, tool


def _refresh_resolved_cli_details(snapshot: PlatformSnapshot, project: Path) -> list[dict[str, Any]] | None:
    path = project / ".ai/resolved-context.yaml"
    if not path.is_file():
        return None
    context = _load_yaml(path)
    capability_ids = context.get("capabilities", [])
    if not isinstance(capability_ids, list) or not all(isinstance(item, str) for item in capability_ids):
        raise DoAgentError(f"contexto CLI inválido: {path}")
    details = _cli_details(snapshot, capability_ids)
    context["cli_details"] = details
    _write_yaml(path, context)
    return details


def install_cli(
    snapshot: PlatformSnapshot, *, project: Path, confirmed_client: str,
    environment: str, tool_id: str, approved_tool_id: str | None = None,
) -> dict[str, Any]:
    """Plan or install one exact, capability-scoped CLI from its official registry."""
    project = project.resolve()
    validated = validate_project(snapshot, project=project, confirmed_client=confirmed_client, environment=environment)
    enabled = {
        item["id"] for item in _cli_catalog(snapshot)
        if any(
            cap["status"] == "active" and cap["id"] in item.get("capabilities", [])
            for cap in validated["capabilities"]
        )
    }
    if tool_id not in enabled:
        raise DoAgentError(f"CLI não habilitada neste projeto: {tool_id}")
    plan, tool = _cli_installation_plan(snapshot, tool_id)
    if approved_tool_id is None:
        return {"status": "approval-required", "plan": plan}
    if approved_tool_id != tool_id:
        raise DoAgentError("--approve-install deve repetir exatamente o ID de --tool")

    current = _cli_details(snapshot, tool["capabilities"])
    state = next(item["state"] for item in current if item["id"] == tool_id)
    if state == "ready":
        return {"status": "already-installed", "plan": plan}
    manager = "uv" if tool["manager"] == "uv-tool" else "npm"
    executable = shutil.which(manager)
    if not executable:
        raise DoAgentError(f"pré-requisito ausente para {tool_id}: {manager}")
    if tool_id == "powerbi-desktop-bridge":
        node = shutil.which("node")
        if not node:
            raise DoAgentError("pré-requisito ausente para powerbi-desktop-bridge: Node.js 20+")
        try:
            node_version = subprocess.run([node, "--version"], capture_output=True, text=True, timeout=10, check=True)
            match = re.search(r"v?(\d+)\.", node_version.stdout)
            if not match:
                raise ValueError("versão sem número principal")
            major = int(match.group(1))
        except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired, ValueError) as exc:
            raise DoAgentError("versão do Node.js não pôde ser verificada") from exc
        if major < 20:
            raise DoAgentError("powerbi-desktop-bridge requer Node.js 20+")
    if tool["manager"] == "uv-tool":
        command = [
            executable, "tool", "install", f"{tool['package']}=={tool['version']}",
            "--default-index", tool["registry"], "--no-python-downloads",
        ]
        if state == "unsupported-version":
            command.append("--force")
    else:
        command = [
            executable, "install", "--global", f"{tool['package']}@{tool['version']}",
            f"--registry={tool['registry']}", "--ignore-scripts", "--no-audit", "--no-fund",
        ]
    try:
        subprocess.run(command, check=True, capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        raise DoAgentError(f"instalação da CLI {tool_id} falhou: {type(exc).__name__}") from exc
    installed = next(item for item in _cli_details(snapshot, tool["capabilities"]) if item["id"] == tool_id)
    if installed["state"] != "ready":
        raise DoAgentError(f"CLI {tool_id} instalada, mas a versão fixada não ficou disponível no PATH")
    path = project / ".ai/cli-installations.yaml"
    data: dict[str, Any] = _load_yaml(path) if path.is_file() else {"version": 1, "installations": []}
    installations = data.get("installations", [])
    if not isinstance(installations, list):
        raise DoAgentError(f"recibo CLI inválido: {path}")
    rows = [item for item in installations if isinstance(item, dict) and item.get("tool") != tool_id]
    rows.append({key: plan[key] for key in ("tool", "package", "version", "manager", "registry")})
    _write_yaml(path, {"version": 1, "installations": rows})
    result: dict[str, Any] = {"status": "installed", "plan": plan, "receipt": ".ai/cli-installations.yaml"}
    if details := _refresh_resolved_cli_details(snapshot, project):
        result["cli_details"] = details
    return result


def _powershell_command() -> str:
    """Prefer PowerShell 7 for UTF-8 installers, retaining Windows fallback."""
    return shutil.which("pwsh") or "powershell"


def install_mcp(
    snapshot: PlatformSnapshot,
    *,
    project: Path,
    confirmed_client: str,
    environment: str,
    server_id: str,
    approved_server_id: str | None = None,
) -> dict[str, Any]:
    """Plan or execute one explicitly approved, catalogue-pinned MCP installer."""
    project = project.resolve()
    validated = validate_project(snapshot, project=project, confirmed_client=confirmed_client, environment=environment)
    enabled = {server for capability in validated["capabilities"] for server in capability.get("mcp_servers", [])}
    if server_id not in enabled:
        raise DoAgentError(f"MCP não está habilitado neste projeto: {server_id}")
    plan, installation = _mcp_installation_plan(snapshot, project=project, server_id=server_id)
    if approved_server_id is None:
        return {"status": "approval-required", "plan": plan}
    if approved_server_id != server_id:
        raise DoAgentError("--approve-install deve repetir exatamente o ID de --server")

    kit = str(plan["kit"])
    installer_args: list[str] = []
    if server_id == "databricks-local":
        installer_args = ["-DatabricksProfile", f"{confirmed_client}-{environment.lower()}"]
    if plan["scope"] == "project":
        source_root = project / kit
        if source_root.exists():
            raise DoAgentError(f"o diretório do kit já existe no projeto: {kit}")
        temporary_root = Path(tempfile.mkdtemp(prefix="do-agent-mcp-kit-"))
        try:
            fetched = _fetch_mcp_kit(installation, temporary_root / "source")
            shutil.copytree(fetched / kit, source_root)
            entrypoint = source_root / str(plan["entrypoint"])
            if not entrypoint.is_file():
                raise DoAgentError("entrypoint declarado não existe no kit aprovado")
            subprocess.run(
                [
                    _powershell_command(), "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(entrypoint),
                    *installer_args,
                ],
                cwd=project,
                check=True,
            )
        except DoAgentError:
            if source_root.exists():
                shutil.rmtree(source_root)
            raise
        except (OSError, subprocess.CalledProcessError) as exc:
            if source_root.exists():
                shutil.rmtree(source_root)
            raise DoAgentError(f"instalação do MCP falhou: {getattr(exc, 'stderr', None) or str(exc)}") from exc
        finally:
            shutil.rmtree(temporary_root, ignore_errors=True)
    else:
        source_root = default_mcp_kits_dir() / str(plan["source"]["commit"])
        if source_root.exists():
            try:
                actual_commit = _run_git(["rev-parse", "HEAD"], source_root)
            except DoAgentError as exc:
                raise DoAgentError("cache persistente do kit global é inválido") from exc
            if actual_commit != plan["source"]["commit"]:
                raise DoAgentError("cache persistente do kit global não corresponde ao commit aprovado")
        else:
            _fetch_mcp_kit(installation, source_root)
        entrypoint = source_root / kit / str(plan["entrypoint"])
        if not entrypoint.is_file():
            raise DoAgentError("entrypoint declarado não existe no kit aprovado")
        try:
            subprocess.run(
                [
                    _powershell_command(), "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(entrypoint),
                    *installer_args,
                ],
                cwd=entrypoint.parent,
                check=True,
            )
        except (OSError, subprocess.CalledProcessError) as exc:
            raise DoAgentError(f"instalação do MCP falhou: {getattr(exc, 'stderr', None) or str(exc)}") from exc

    _record_mcp_installation(project, plan)
    result: dict[str, Any] = {"status": "installed", "plan": plan, "receipt": ".ai/mcp-installations.yaml"}
    if details := _refresh_resolved_mcp_details(snapshot, project):
        result["mcp_details"] = details
    return result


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
        current.add_argument("--owner", required=True)
        current.add_argument("--environment", required=True)
        current.add_argument("--confirm-client", required=True)
        current.add_argument("--intent")
        _add_platform_arguments(current)

    validate = subparsers.add_parser("validate")
    validate.add_argument("--project", type=Path, required=True)
    validate.add_argument("--confirm-client", required=True)
    validate.add_argument("--environment", required=True)
    _add_platform_arguments(validate)

    discover = subparsers.add_parser("discover")
    discover.add_argument("--project", type=Path, required=True)
    _add_platform_arguments(discover)

    plan = subparsers.add_parser("plan")
    plan.add_argument("--project", type=Path)
    plan.add_argument("--intent", required=True)
    _add_platform_arguments(plan)

    compose = subparsers.add_parser("compose")
    compose.add_argument("--project", type=Path, required=True)
    compose.add_argument("--confirm-client", required=True)
    compose.add_argument("--environment", required=True)
    compose.add_argument("--approve-capability", action="append", required=True)
    _add_platform_arguments(compose)

    ci = subparsers.add_parser("ci")
    ci.add_argument("--project", type=Path, required=True)
    ci.add_argument("--confirm-client", required=True)
    ci.add_argument("--environment", required=True)
    ci.add_argument("--profile", required=True)
    ci.add_argument("--approve-profile")
    ci.add_argument("--expected-commit")
    _add_platform_arguments(ci)

    documentation = subparsers.add_parser("documentation")
    documentation.add_argument("--project", type=Path, required=True)
    documentation.add_argument("--confirm-client", required=True)
    documentation.add_argument("--environment", required=True)
    documentation.add_argument("--destination", default="docs")
    documentation.add_argument("--apply", action="store_true")
    documentation.add_argument("--expected-commit")
    _add_platform_arguments(documentation)
    resolve = subparsers.add_parser("resolve")
    resolve.add_argument("--project", type=Path, required=True)
    resolve.add_argument("--confirm-client", required=True)
    resolve.add_argument("--environment", required=True)
    resolve.add_argument("--capability", action="append", required=True)
    resolve.add_argument("--task", required=True)
    _add_platform_arguments(resolve)

    install = subparsers.add_parser("install-mcp")
    install.add_argument("--project", type=Path, required=True)
    install.add_argument("--confirm-client", required=True)
    install.add_argument("--environment", required=True)
    install.add_argument("--server", required=True)
    install.add_argument("--approve-install")
    _add_platform_arguments(install)

    install_cli_parser = subparsers.add_parser("install-cli")
    install_cli_parser.add_argument("--project", type=Path, required=True)
    install_cli_parser.add_argument("--confirm-client", required=True)
    install_cli_parser.add_argument("--environment", required=True)
    install_cli_parser.add_argument("--tool", required=True)
    install_cli_parser.add_argument("--approve-install")
    _add_platform_arguments(install_cli_parser)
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
                owner=args.owner,
                environment=args.environment,
                confirmed_client=args.confirm_client,
                intent=args.intent,
            )
        elif args.command == "validate":
            result = validate_project(
                snapshot,
                project=args.project,
                confirmed_client=args.confirm_client,
                environment=args.environment,
            )
        elif args.command == "discover":
            result = discover_project(snapshot, args.project)
            result["platform"] = {
                "repository": snapshot.repository,
                "ref": snapshot.ref,
                "commit": snapshot.commit,
            }
        elif args.command == "plan":
            result = plan_project_intent(snapshot, args.intent, args.project)
            result["platform"] = {
                "repository": snapshot.repository,
                "ref": snapshot.ref,
                "commit": snapshot.commit,
            }
        elif args.command == "compose":
            result = compose_project(
                snapshot,
                project=args.project,
                confirmed_client=args.confirm_client,
                environment=args.environment,
                capability_ids=args.approve_capability,
            )
        elif args.command == "ci":
            result = ci_project(
                snapshot,
                project=args.project,
                confirmed_client=args.confirm_client,
                environment=args.environment,
                profile_id=args.profile,
                approved_profile_id=args.approve_profile,
                expected_commit=args.expected_commit,
            )
        elif args.command == "documentation":
            result = documentation_project(
                snapshot,
                project=args.project,
                confirmed_client=args.confirm_client,
                environment=args.environment,
                destination=args.destination,
                apply=args.apply,
                expected_commit=args.expected_commit,
            )
        elif args.command == "install-mcp":
            result = install_mcp(
                snapshot,
                project=args.project,
                confirmed_client=args.confirm_client,
                environment=args.environment,
                server_id=args.server,
                approved_server_id=args.approve_install,
            )
        elif args.command == "install-cli":
            result = install_cli(
                snapshot,
                project=args.project,
                confirmed_client=args.confirm_client,
                environment=args.environment,
                tool_id=args.tool,
                approved_tool_id=args.approve_install,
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
