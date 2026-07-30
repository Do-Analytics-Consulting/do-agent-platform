#!/usr/bin/env python3
"""Create an agent, register it in the catalog and initialize path ownership."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = Path(__file__).resolve().parent / "agent_template"
VALID_ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def write_yaml(path: Path, value: Any) -> None:
    path.write_text(
        yaml.safe_dump(value, sort_keys=False, allow_unicode=True, width=100),
        encoding="utf-8",
    )


def validate_id(value: str) -> str:
    if not VALID_ID.fullmatch(value) or len(value) > 64:
        raise argparse.ArgumentTypeError("use lowercase kebab-case com até 64 caracteres")
    return value


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", required=True, type=validate_id)
    parser.add_argument("--domain", required=True, type=validate_id)
    parser.add_argument("--type", required=True, choices=["coordinator", "specialist", "reviewer"])
    parser.add_argument("--owner", required=True, type=validate_id)
    args = parser.parse_args()
    target = ROOT / "agents" / args.domain / args.id
    catalog_path = ROOT / "catalog.yaml"
    catalog = yaml.safe_load(catalog_path.read_text(encoding="utf-8"))
    if target.exists() or any(item["id"] == args.id for item in catalog["agents"]):
        parser.error(f"agente duplicado: {args.id}")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE, target)
    display_name = " ".join(word.capitalize() for word in args.id.split("-"))
    replacements = {
        "__ID__": args.id,
        "__NAME__": display_name,
        "__DOMAIN__": args.domain,
        "__TYPE__": args.type,
        "__OWNER__": args.owner,
    }
    for path in target.rglob("*"):
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            for old, new in replacements.items():
                text = text.replace(old, new)
            path.write_text(text, encoding="utf-8")
    manifest = {
        "id": args.id,
        "name": display_name,
        "version": "0.1.0",
        "status": "planned",
        "type": args.type,
        "domain": args.domain,
        "owner": args.owner,
        "description": f"Agente {args.type} para {display_name}.",
        "objective": f"Executar somente o domínio {display_name} com rastreabilidade.",
        "responsibilities": ["Analisar o escopo autorizado", "Entregar artefatos do domínio"],
        "forbidden_responsibilities": [
            "Atuar fora do domínio",
            "Acessar produção diretamente",
            "Expor segredos",
        ],
        "owns_paths": [f"agents/{args.domain}/{args.id}/**", f"evidence/{args.id}/**"],
        "read_only_paths": ["skills/**", "standards/**", "contracts/**"],
        "forbidden_paths": [".github/**", "policies/**", "**/.env", "**/secrets/**"],
        "dependencies": [
            "do-security",
            "do-quality",
            "do-documentation",
            "do-git-delivery",
        ],
        "tools": {
            "allowed": ["filesystem:scoped", "git:branch", "tests:local"],
            "denied": ["production:write", "secrets:read"],
        },
        "mcp": {
            "allowed_servers": ["github"],
            "denied_servers": ["unregistered", "production-unapproved"],
        },
        "required_inputs": [
            "task",
            "project_context",
            "client_id",
            "environment",
            "acceptance_criteria",
        ],
        "required_outputs": [
            "deliverables",
            "tests",
            "documentation",
            "evidence",
            "risks",
            "assumptions",
        ],
        "quality_gates": [
            "scope-validation",
            "path-ownership",
            "tests-pass",
            "secret-scan",
            "human-review",
        ],
        "handoff_targets": {"coordination": "delivery-orchestrator-agent"},
        "production_access": False,
        "human_approval_required": True,
    }
    write_yaml(target / "manifest.yaml", manifest)
    catalog["agents"].append(
        {
            "id": args.id,
            "version": "0.1.0",
            "status": "planned",
            "path": target.relative_to(ROOT).as_posix(),
            "dependencies": manifest["dependencies"],
            "owner": args.owner,
            "technologies": [args.domain],
            "category": args.domain,
            "allowed_mcps": ["github"],
        }
    )
    write_yaml(catalog_path, catalog)
    ownership_path = ROOT / "policies/path-ownership.yaml"
    ownership = yaml.safe_load(ownership_path.read_text(encoding="utf-8"))
    ownership["agents"].append(
        {
            "id": args.id,
            "read": manifest["read_only_paths"],
            "write": manifest["owns_paths"],
            "suggest": ["docs/**", "skills/**"],
            "never_modify": manifest["forbidden_paths"],
        }
    )
    write_yaml(ownership_path, ownership)
    result = subprocess.run([sys.executable, str(ROOT / "scripts/validate_all.py")], cwd=ROOT)
    if result.returncode:
        print("Gerado, mas a validação final falhou; revise as mensagens.", file=sys.stderr)
        return result.returncode
    print(f"Agente criado: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
