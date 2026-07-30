#!/usr/bin/env python3
"""Create and register a platform skill from the governed template."""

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
TEMPLATE = Path(__file__).resolve().parent / "skill_template"
VALID_ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def valid_id(value: str) -> str:
    if not VALID_ID.fullmatch(value) or len(value) > 64:
        raise argparse.ArgumentTypeError("use lowercase kebab-case com até 64 caracteres")
    return value


def write_yaml(path: Path, value: Any) -> None:
    path.write_text(
        yaml.safe_dump(value, sort_keys=False, allow_unicode=True, width=100),
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", required=True, type=valid_id)
    parser.add_argument("--category", required=True)
    parser.add_argument("--owner", required=True, type=valid_id)
    args = parser.parse_args()
    if not all(VALID_ID.fullmatch(part) for part in args.category.split("/")):
        parser.error("category deve usar segmentos kebab-case")
    target = ROOT / "skills" / args.category / args.id
    catalog_path = ROOT / "catalog.yaml"
    catalog = yaml.safe_load(catalog_path.read_text(encoding="utf-8"))
    catalog_id = f"database-{args.id}" if args.category == "database" else args.id
    if target.exists() or any(item["id"] == catalog_id for item in catalog["skills"]):
        parser.error(f"skill duplicada: {catalog_id}")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE, target)
    display = " ".join(word.capitalize() for word in args.id.split("-"))
    replacements = {
        "__ID__": args.id,
        "__CATALOG_ID__": catalog_id,
        "__NAME__": display,
        "__CATEGORY__": args.category,
        "__OWNER__": args.owner,
    }
    for path in target.rglob("*"):
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            for old, new in replacements.items():
                text = text.replace(old, new)
            path.write_text(text, encoding="utf-8")
    manifest = {
        "id": catalog_id,
        "name": display,
        "version": "0.1.0",
        "status": "planned",
        "category": args.category,
        "owner": args.owner,
        "description": f"Aplica {display}. Use em tarefas e revisões deste domínio.",
        "dependencies": [
            "do-security",
            "do-quality",
            "do-documentation",
        ],
        "required_inputs": [
            "objective",
            "context",
            "environment",
            "acceptance_criteria",
        ],
        "required_outputs": [
            "artifact",
            "tests",
            "documentation",
            "evidence",
            "risks",
            "assumptions",
        ],
        "scope": [f"skills/{args.category}/{args.id}/**"],
        "production_access": False,
        "human_approval_required": True,
    }
    write_yaml(target / "manifest.yaml", manifest)
    catalog["skills"].append(
        {
            "id": catalog_id,
            "version": "0.1.0",
            "status": "planned",
            "path": target.relative_to(ROOT).as_posix(),
            "dependencies": manifest["dependencies"],
            "owner": args.owner,
            "technologies": [args.category.split("/")[0]],
            "category": args.category,
            "allowed_mcps": [],
        }
    )
    write_yaml(catalog_path, catalog)
    ownership_path = ROOT / "policies/path-ownership.yaml"
    ownership = yaml.safe_load(ownership_path.read_text(encoding="utf-8"))
    ownership["roles"].append(
        {
            "id": f"skill-maintainer-{catalog_id}",
            "write": [f"skills/{args.category}/{args.id}/**"],
            "never_modify": ["**/.env", "**/secrets/**"],
        }
    )
    write_yaml(ownership_path, ownership)
    result = subprocess.run([sys.executable, str(ROOT / "scripts/validate_all.py")], cwd=ROOT)
    if result.returncode:
        print("Gerada, mas a validação final falhou; revise as mensagens.", file=sys.stderr)
        return result.returncode
    print(f"Skill criada: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
