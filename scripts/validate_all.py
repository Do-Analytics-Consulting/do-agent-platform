#!/usr/bin/env python3
"""Validate platform YAML, schemas, catalog, dependencies and structures."""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
EVALS = {"positive", "negative", "boundary", "security", "quality"}
STATUSES = {"planned", "experimental", "active", "deprecated", "retired"}
ENVIRONMENTS = {"local", "dev", "hml", "prod"}
DISCOVERY_RULE_KINDS = {
    "directory_names",
    "directory_suffixes",
    "file_extensions",
    "file_names",
    "path_globs",
    "text_terms",
}
REQUIRED_AGENT_FILES = {"README.md", "manifest.yaml", "instructions.md", "workflow.md", "handoffs.yaml"}


def load_yaml(path: Path) -> Any:
    with path.open(encoding="utf-8") as stream:
        return yaml.safe_load(stream)


def find_cycles(graph: dict[str, list[str]]) -> list[list[str]]:
    cycles: list[list[str]] = []
    state: dict[str, int] = defaultdict(int)
    stack: list[str] = []

    def visit(node: str) -> None:
        state[node] = 1
        stack.append(node)
        for child in graph.get(node, []):
            if child not in graph:
                continue
            if state[child] == 0:
                visit(child)
            elif state[child] == 1:
                start = stack.index(child)
                cycles.append(stack[start:] + [child])
        stack.pop()
        state[node] = 2

    for node in graph:
        if state[node] == 0:
            visit(node)
    return cycles


def skill_frontmatter(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
    if not match:
        raise ValueError("frontmatter ausente ou inválido")
    value = yaml.safe_load(match.group(1))
    allowed_fields = {"name", "description", "metadata", "compatibility", "license", "parent", "allowed-tools"}
    if not isinstance(value, dict) or not {"name", "description"} <= set(value) or set(value) - allowed_fields:
        raise ValueError("frontmatter possui campos não suportados")
    if value["name"] != path.parent.name:
        raise ValueError("name deve ser igual ao nome da pasta")
    if not isinstance(value["description"], str) or len(value["description"]) < 40:
        raise ValueError("description deve explicar claramente o gatilho")
    if "metadata" in value and not isinstance(value["metadata"], dict):
        raise ValueError("metadata deve ser um objeto quando informado")
    for field in {"compatibility", "license", "parent", "allowed-tools"} & set(value):
        if not isinstance(value[field], str) or not value[field]:
            raise ValueError(f"{field} deve ser texto não vazio quando informado")
    return value


def validate() -> list[str]:
    errors: list[str] = []
    ignored = {".git", ".venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}
    yaml_files = [
        path
        for path in ROOT.rglob("*")
        if path.suffix in {".yaml", ".yml"} and not any(part in ignored for part in path.parts)
    ]
    for path in yaml_files:
        try:
            load_yaml(path)
        except yaml.YAMLError as exc:
            errors.append(f"YAML inválido {path.relative_to(ROOT)}: {exc}")

    schema_dir = ROOT / "contracts"
    schemas: dict[str, Any] = {}
    for path in schema_dir.glob("*.schema.json"):
        try:
            schema = json.loads(path.read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)
            schemas[path.stem.removesuffix(".schema")] = schema
        except (json.JSONDecodeError, Exception) as exc:
            errors.append(f"Schema inválido {path.relative_to(ROOT)}: {exc}")

    capability_path = ROOT / "templates/client-project/.ai/capabilities.yaml"
    capabilities: dict[str, Any] | None = None
    try:
        capabilities = load_yaml(capability_path)
        for issue in Draft202012Validator(schemas["client-capabilities"]).iter_errors(capabilities):
            location = ".".join(str(part) for part in issue.absolute_path)
            errors.append(f"{capability_path.relative_to(ROOT)}{'.' + location if location else ''}: {issue.message}")
    except (OSError, KeyError, TypeError, yaml.YAMLError) as exc:
        errors.append(f"Capabilities de cliente inválidas: {exc}")

    catalog_path = ROOT / "catalog.yaml"
    try:
        catalog = load_yaml(catalog_path)
    except (OSError, yaml.YAMLError) as exc:
        return [f"Catálogo inválido: {exc}"]
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if catalog.get("version") != version:
        errors.append("VERSION diverge de catalog.yaml")

    plugin_manifest_path = ROOT / "plugins/do-agent/.codex-plugin/plugin.json"
    marketplace_path = ROOT / ".agents/plugins/marketplace.json"
    try:
        plugin_manifest = json.loads(plugin_manifest_path.read_text(encoding="utf-8"))
        plugin_version = plugin_manifest.get("version", "").split("+", 1)[0]
        if plugin_manifest.get("name") != "do-agent":
            errors.append("Manifesto do plugin deve declarar name do-agent")
        if plugin_version != version:
            errors.append("VERSION diverge da versão-base do plugin do-agent")
        prompts = plugin_manifest.get("interface", {}).get("defaultPrompt", [])
        if not isinstance(prompts, list) or len(prompts) > 3:
            errors.append("Plugin do-agent deve declarar no máximo três defaultPrompt")
        skills_path = plugin_manifest.get("skills")
        if not isinstance(skills_path, str) or not (plugin_manifest_path.parent.parent / skills_path).is_dir():
            errors.append("Plugin do-agent referencia diretório de skills inexistente")

        marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
        entries = [item for item in marketplace.get("plugins", []) if item.get("name") == "do-agent"]
        if len(entries) != 1:
            errors.append("Marketplace deve registrar exatamente um plugin do-agent")
        elif entries[0].get("source", {}).get("path") != "./plugins/do-agent":
            errors.append("Marketplace referencia caminho incorreto para o plugin do-agent")

        plugins_manifest = load_yaml(ROOT / "plugins/manifest.yaml")
        if plugins_manifest.get("status") != "active":
            errors.append("Componente plugins deve estar active")
    except (OSError, AttributeError, TypeError, json.JSONDecodeError, yaml.YAMLError) as exc:
        errors.append(f"Metadados do plugin do-agent inválidos: {exc}")

    agent_dirs = [path for path in (ROOT / "agents").glob("*/*") if path.is_dir() and path.parent.name != "_template"]
    skill_dirs = [path.parent for path in (ROOT / "skills").rglob("SKILL.md") if "_template" not in path.parts]
    catalog_agents = {item["id"]: item for item in catalog.get("agents", [])}
    catalog_skills = {item["id"]: item for item in catalog.get("skills", [])}
    catalog_mcps = {item["id"] for item in catalog.get("mcps", [])}
    discovery_path = ROOT / "adapters/project-discovery.yaml"
    try:
        discovery = load_yaml(discovery_path)
        profiles = discovery["capabilities"]
        if discovery.get("version") != 1 or not isinstance(profiles, list):
            raise ValueError("version deve ser 1 e capabilities deve ser uma lista")
        profile_ids = [profile.get("id") for profile in profiles]
        if len(profile_ids) != len(set(profile_ids)):
            errors.append("IDs duplicados em adapters/project-discovery.yaml")
        for profile in profiles:
            profile_id = profile.get("id", "desconhecido")
            agent_id = profile.get("agent")
            if agent_id not in catalog_agents:
                errors.append(f"Perfil de descoberta {profile_id} referencia agente inexistente {agent_id}")
            if not set(profile.get("environments", [])) <= ENVIRONMENTS:
                errors.append(f"Perfil de descoberta {profile_id} possui ambiente inválido")
            for mcp_id in profile.get("mcp_preferences", []):
                if mcp_id not in catalog_mcps:
                    errors.append(f"Perfil de descoberta {profile_id} referencia MCP inexistente {mcp_id}")
            intent_terms = profile.get("intent_terms", [])
            if not isinstance(intent_terms, list) or any(
                not isinstance(item, str) or not item for item in intent_terms
            ):
                errors.append(f"Perfil de descoberta {profile_id} possui intent_terms inválidos")
            signals = profile.get("signals")
            if not isinstance(signals, dict) or not signals:
                errors.append(f"Perfil de descoberta {profile_id} não possui sinais")
                continue
            unknown_rules = set(signals) - DISCOVERY_RULE_KINDS
            if unknown_rules:
                errors.append(f"Perfil de descoberta {profile_id} possui regras desconhecidas {sorted(unknown_rules)}")
            for rule_kind, rules in signals.items():
                if not isinstance(rules, list):
                    errors.append(f"Perfil de descoberta {profile_id}.{rule_kind} deve ser lista")
                    continue
                for rule in rules:
                    if (
                        not isinstance(rule, dict)
                        or not isinstance(rule.get("value"), str)
                        or not rule["value"]
                        or not isinstance(rule.get("weight"), int)
                        or rule["weight"] <= 0
                    ):
                        errors.append(f"Regra inválida em perfil de descoberta {profile_id}.{rule_kind}")
        for gap in discovery.get("known_gaps", []):
            if (
                not isinstance(gap, dict)
                or not isinstance(gap.get("id"), str)
                or not gap["id"]
                or not isinstance(gap.get("label"), str)
                or not gap["label"]
                or not isinstance(gap.get("message"), str)
                or not gap["message"]
                or not isinstance(gap.get("intent_terms"), list)
                or any(not isinstance(item, str) or not item for item in gap["intent_terms"])
            ):
                errors.append("Lacuna inválida em adapters/project-discovery.yaml")
    except (OSError, KeyError, TypeError, ValueError, yaml.YAMLError) as exc:
        errors.append(f"Adaptador de descoberta inválido: {exc}")
    if capabilities:
        for capability in capabilities.get("capabilities", []):
            capability_id = capability.get("id", "desconhecida")
            agent_id = capability.get("agent")
            if agent_id and agent_id not in catalog_agents:
                errors.append(f"Capability {capability_id} referencia agente inexistente {agent_id}")
            for skill_id in capability.get("skills", []):
                if skill_id not in catalog_skills:
                    errors.append(f"Capability {capability_id} referencia skill inexistente {skill_id}")
            for mcp_id in capability.get("mcp_servers", []):
                if mcp_id not in catalog_mcps:
                    errors.append(f"Capability {capability_id} referencia MCP inexistente {mcp_id}")
    if len(catalog_agents) != len(catalog.get("agents", [])):
        errors.append("IDs de agentes duplicados no catálogo")
    if len(catalog_skills) != len(catalog.get("skills", [])):
        errors.append("IDs de skills duplicados no catálogo")
    if len(agent_dirs) != len(catalog_agents):
        errors.append(f"Catálogo possui {len(catalog_agents)} agentes, filesystem possui {len(agent_dirs)}")
    if len(skill_dirs) != len(catalog_skills):
        errors.append(f"Catálogo possui {len(catalog_skills)} skills, filesystem possui {len(skill_dirs)}")

    for path in agent_dirs:
        missing = REQUIRED_AGENT_FILES - {item.name for item in path.iterdir()}
        if missing:
            errors.append(f"{path.relative_to(ROOT)} sem {sorted(missing)}")
            continue
        try:
            manifest = load_yaml(path / "manifest.yaml")
            for issue in Draft202012Validator(schemas["agent-manifest"]).iter_errors(manifest):
                errors.append(f"{path.relative_to(ROOT)}/manifest.yaml: {issue.message}")
            if manifest["id"] not in catalog_agents:
                errors.append(f"Agente {manifest['id']} ausente do catálogo")
            else:
                entry = catalog_agents[manifest["id"]]
                if entry.get("status") != manifest.get("status"):
                    errors.append(
                        f"Agente {manifest['id']}: status diverge "
                        f"(catálogo {entry.get('status')}, manifesto {manifest.get('status')})"
                    )
                if sorted(entry.get("dependencies") or []) != sorted(manifest.get("dependencies") or []):
                    errors.append(f"Agente {manifest['id']}: dependências divergem entre catálogo e manifesto")
                catalog_mcp = sorted(entry.get("allowed_mcps") or [])
                manifest_mcp = sorted((manifest.get("mcp") or {}).get("allowed_servers") or [])
                if catalog_mcp != manifest_mcp:
                    errors.append(
                        f"Agente {manifest['id']}: MCPs permitidos divergem "
                        f"(catálogo {catalog_mcp}, manifesto {manifest_mcp})"
                    )
            for category in EVALS:
                case = path / "evaluations" / category / "cases.yaml"
                if not case.exists() or not (load_yaml(case) or {}).get("cases"):
                    errors.append(f"{path.relative_to(ROOT)} sem avaliação {category}")
        except (OSError, KeyError, TypeError, yaml.YAMLError) as exc:
            errors.append(f"Agente inválido {path.relative_to(ROOT)}: {exc}")

    skill_graph: dict[str, list[str]] = {}
    seen_skill_paths: set[str] = set()
    for path in skill_dirs:
        try:
            skill_frontmatter(path / "SKILL.md")
            manifest = load_yaml(path / "manifest.yaml")
            for issue in Draft202012Validator(schemas["skill-manifest"]).iter_errors(manifest):
                errors.append(f"{path.relative_to(ROOT)}/manifest.yaml: {issue.message}")
            skill_id = manifest["id"]
            if skill_id not in catalog_skills:
                errors.append(f"Skill {skill_id} ausente do catálogo")
            else:
                entry = catalog_skills[skill_id]
                if entry.get("status") != manifest.get("status"):
                    errors.append(
                        f"Skill {skill_id}: status diverge "
                        f"(catálogo {entry.get('status')}, manifesto {manifest.get('status')})"
                    )
                if sorted(entry.get("dependencies") or []) != sorted(manifest.get("dependencies") or []):
                    errors.append(f"Skill {skill_id}: dependências divergem entre catálogo e manifesto")
            expected_path = path.relative_to(ROOT).as_posix()
            if expected_path in seen_skill_paths:
                errors.append(f"Path de skill duplicado: {expected_path}")
            seen_skill_paths.add(expected_path)
            skill_graph[skill_id] = manifest.get("dependencies", [])
            for category in EVALS:
                case = path / "evaluations" / category / "cases.yaml"
                if not case.exists() or not (load_yaml(case) or {}).get("cases"):
                    errors.append(f"{path.relative_to(ROOT)} sem avaliação {category}")
        except (OSError, KeyError, TypeError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"Skill inválida {path.relative_to(ROOT)}: {exc}")

    known_skills = set(skill_graph)
    for owner, dependencies in skill_graph.items():
        for dependency in dependencies:
            if dependency not in known_skills:
                errors.append(f"Skill {owner} depende de skill inexistente {dependency}")
    for cycle in find_cycles(skill_graph):
        errors.append("Dependência circular: " + " -> ".join(cycle))

    mcp_ids = {item["id"] for item in catalog.get("mcps", [])}
    for agent_id, entry in catalog_agents.items():
        for dependency in entry.get("dependencies", []):
            if dependency not in known_skills:
                errors.append(f"Agente {agent_id} depende de skill inexistente {dependency}")
        for server in entry.get("allowed_mcps", []):
            if server not in mcp_ids:
                errors.append(f"Agente {agent_id} referencia MCP inexistente {server}")
        if entry.get("status") not in STATUSES:
            errors.append(f"Status inválido em agente {agent_id}")
    for skill_id, entry in catalog_skills.items():
        if entry.get("status") not in STATUSES:
            errors.append(f"Status inválido em skill {skill_id}")
        path = ROOT / entry["path"]
        if not path.is_dir():
            errors.append(f"Path do catálogo não existe: {entry['path']}")

    major = {
        "agents",
        "skills",
        "mcp",
        "connectors",
        "adapters",
        "contracts",
        "policies",
        "standards",
        "templates",
        "evaluations",
        "generators",
        "scripts",
        "tests",
        "docs",
    }
    for directory in major:
        if not (ROOT / directory / "README.md").exists():
            errors.append(f"Diretório principal sem README: {directory}")
        if not (ROOT / directory / "manifest.yaml").exists():
            errors.append(f"Diretório principal sem manifest.yaml: {directory}")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1
    catalog = load_yaml(ROOT / "catalog.yaml")
    print(
        f"OK: {len(catalog['agents'])} agentes, {len(catalog['skills'])} skills, "
        f"{len(catalog['mcps'])} MCPs; YAML, schemas, catálogo, dependências e estruturas válidos."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
