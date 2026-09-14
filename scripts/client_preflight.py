#!/usr/bin/env python3
"""Confirm client identity and render the effective capability matrix."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
STATUS_LABELS = {
    "active": "Ativo",
    "disabled": "Desativado",
    "planned": "Planejado",
    "blocked": "Bloqueado",
}
PLACEHOLDERS = {"", "replace-me", "client-project"}
ENVIRONMENTS = {"local", "dev", "hml", "prod"}


class ClientContextError(ValueError):
    """Raised when the client context cannot be confirmed safely."""


def load_yaml(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise ClientContextError(f"arquivo obrigatório ausente: {path}")
    value = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ClientContextError(f"YAML deve ser um objeto: {path}")
    return value


def resolve_ai_dir(project: Path) -> Path:
    project = project.resolve()
    ai_dir = project if project.name == ".ai" else project / ".ai"
    if not ai_dir.is_dir():
        raise ClientContextError(f"diretório .ai ausente em {project}")
    return ai_dir


def load_client_context(
    project: Path,
    confirmed_client: str,
    environment: str,
) -> dict[str, Any]:
    ai_dir = resolve_ai_dir(project)
    project_data = load_yaml(ai_dir / "project.yaml")
    client_id = str(project_data.get("client_id", "")).strip()
    display_name = str(project_data.get("display_name", "")).strip()
    owner = str(project_data.get("owner", "")).strip()
    configured_environment = str(project_data.get("environment", "")).lower().strip()
    confirmation = project_data.get("confirmation", {})

    if client_id in PLACEHOLDERS or display_name.lower() in PLACEHOLDERS:
        raise ClientContextError("project.yaml ainda contém identificação de cliente incompleta")
    if owner.lower() in PLACEHOLDERS:
        raise ClientContextError("project.yaml exige owner explícito e válido")
    if confirmation.get("required") is not True or confirmation.get("mode") != "explicit":
        raise ClientContextError("confirmação explícita do cliente deve estar habilitada")
    confirmed_client = confirmed_client.strip()
    if confirmed_client != client_id:
        raise ClientContextError(f"cliente confirmado '{confirmed_client}' diverge do projeto '{client_id}'")
    environment = environment.lower().strip()
    if environment not in ENVIRONMENTS:
        raise ClientContextError(f"ambiente inválido: {environment}")
    if environment != configured_environment:
        raise ClientContextError(f"ambiente confirmado '{environment}' diverge do projeto '{configured_environment}'")

    capability_data = load_yaml(ai_dir / "capabilities.yaml")
    capability_schema = json.loads((ROOT / "contracts/client-capabilities.schema.json").read_text(encoding="utf-8"))
    schema_issues = sorted(
        Draft202012Validator(capability_schema).iter_errors(capability_data),
        key=lambda issue: list(issue.absolute_path),
    )
    if schema_issues:
        issue = schema_issues[0]
        location = ".".join(str(part) for part in issue.absolute_path) or "root"
        raise ClientContextError(f"capabilities.yaml inválido em {location}: {issue.message}")
    agents_data = load_yaml(ai_dir / "agents.yaml")
    mcp_data = load_yaml(ai_dir / "mcp-bindings.yaml")
    enabled_agents = set(agents_data.get("enabled", []))
    enabled_mcps = {item.get("server") for item in mcp_data.get("bindings", []) if item.get("enabled") is True}
    registry = load_yaml(ROOT / "mcp/registry.yaml")
    registered_mcps = {item["id"]: item for item in registry.get("servers", [])}
    catalog = load_yaml(ROOT / "catalog.yaml")
    known_agents = {item["id"]: item for item in catalog.get("agents", [])}
    known_skills = {item["id"]: item for item in catalog.get("skills", [])}

    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    for capability in capability_data.get("capabilities", []):
        capability_id = str(capability.get("id", "")).strip()
        if not capability_id or capability_id in seen:
            raise ClientContextError(f"capability id inválido ou duplicado: {capability_id}")
        seen.add(capability_id)
        configured_status = str(capability.get("status", "")).lower()
        if configured_status not in {"active", "disabled", "planned"}:
            raise ClientContextError(f"status inválido em {capability_id}: {configured_status}")
        effective_status = configured_status
        blockers: list[str] = []
        allowed_environments = capability.get("environments", [])
        agent = capability.get("agent")
        mcp_servers = capability.get("mcp_servers", [])

        if configured_status == "active":
            if environment not in allowed_environments:
                blockers.append(f"indisponível em {environment.upper()}")
            if agent and agent not in known_agents:
                blockers.append(f"agente {agent} não registrado")
            elif agent:
                if known_agents[agent].get("status") not in {"active", "experimental"}:
                    blockers.append(f"agente {agent} ainda {known_agents[agent].get('status')}")
                if agent not in enabled_agents:
                    blockers.append(f"agente {agent} não habilitado")
            for skill in capability.get("skills", []):
                if skill not in known_skills:
                    blockers.append(f"skill {skill} não registrada")
                elif known_skills[skill].get("status") not in {"active", "experimental"}:
                    blockers.append(f"skill {skill} ainda {known_skills[skill].get('status')}")
            for server in mcp_servers:
                if server not in registered_mcps:
                    blockers.append(f"MCP {server} não registrado")
                else:
                    if registered_mcps[server].get("status") != "active":
                        blockers.append(f"MCP {server} ainda {registered_mcps[server].get('status')}")
                    if server not in enabled_mcps:
                        blockers.append(f"MCP {server} não habilitado")
            if capability_id == "brand" and not (ai_dir / "brand/brand.yaml").is_file():
                blockers.append("configuração de marca ausente")
            if blockers:
                effective_status = "blocked"

        rows.append(
            {
                "id": capability_id,
                "label": capability.get("label", capability_id),
                "configured_status": configured_status,
                "status": effective_status,
                "status_label": STATUS_LABELS[effective_status],
                "agent": agent,
                "skills": capability.get("skills", []),
                "mcp_servers": mcp_servers,
                "environments": allowed_environments,
                "notes": "; ".join(blockers) or capability.get("notes", ""),
            }
        )

    if not rows:
        raise ClientContextError("nenhuma capability configurada")
    return {
        "confirmation": {
            "confirmed": True,
            "client_id": client_id,
            "display_name": display_name,
            "owner": owner,
            "environment": environment,
            "repository": str(ai_dir.parent),
        },
        "capabilities": rows,
    }


def render_markdown(context: dict[str, Any]) -> str:
    confirmation = context["confirmation"]
    lines = [
        "## Confirmação do cliente",
        "",
        f"- Cliente: **{confirmation['display_name']}** (`{confirmation['client_id']}`)",
        f"- Ambiente: **{confirmation['environment'].upper()}**",
        f"- Repositório: `{confirmation['repository']}`",
        "- Confirmação: **Confirmado**",
        "",
        "## Matriz de capacidades",
        "",
        "| Capacidade | Status | Agente | Skills | MCPs | Ambientes | Observação |",
        "|---|---|---|---|---|---|---|",
    ]
    for item in context["capabilities"]:
        lines.append(
            "| {label} | {status} | {agent} | {skills} | {mcps} | {envs} | {notes} |".format(
                label=item["label"],
                status=item["status_label"],
                agent=item["agent"] or "—",
                skills=", ".join(item["skills"]) or "—",
                mcps=", ".join(item["mcp_servers"]) or "—",
                envs=", ".join(value.upper() for value in item["environments"]) or "—",
                notes=item["notes"] or "—",
            )
        )
    return "\n".join(lines)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--confirm-client", required=True)
    parser.add_argument("--environment", required=True)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args()
    try:
        context = load_client_context(
            args.project,
            args.confirm_client,
            args.environment,
        )
    except ClientContextError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if args.format == "json":
        print(json.dumps(context, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(context))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
