#!/usr/bin/env python3
"""Fail when the branch actor changes unauthorized paths."""

from __future__ import annotations

import argparse
import fnmatch
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]


def matches(path: str, pattern: str) -> bool:
    normalized = path.replace("\\", "/")
    if pattern == "**":
        return True
    return fnmatch.fnmatchcase(normalized, pattern) or (
        pattern.endswith("/**") and normalized == pattern[:-3].rstrip("/")
    )


def is_allowed(path: str, rule: dict[str, Any]) -> bool:
    if any(matches(path, pattern) for pattern in rule.get("never_modify", [])):
        return False
    return any(matches(path, pattern) for pattern in rule.get("write", []))


def actor_from_branch(branch: str) -> str | None:
    parts = branch.replace("\\", "/").split("/")
    if len(parts) != 3 or not all(parts):
        return None
    if parts[0] == "agent":
        return parts[1]
    if parts[0] == "human":
        return "platform-maintainer"
    if parts[0] == "codex":
        return parts[1]
    return None


def resolve_actor(branch: str, declared_actor: str | None = None) -> str | None:
    branch_actor = actor_from_branch(branch)
    if not branch_actor or (declared_actor and declared_actor != branch_actor):
        return None
    return branch_actor


def changed_files(base: str | None) -> list[str]:
    override = os.getenv("CHANGED_FILES")
    if override is not None:
        return [item.strip().replace("\\", "/") for item in override.splitlines() if item.strip()]
    if not base:
        return []
    result = subprocess.run(
        ["git", "diff", "--name-status", "-z", "--find-renames", f"{base}...HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    entries = result.stdout.split("\0")
    files: list[str] = []
    index = 0
    while index < len(entries) and entries[index]:
        status = entries[index]
        index += 1
        paths = 2 if status.startswith("R") else 1
        files.extend(path.replace("\\", "/") for path in entries[index : index + paths])
        index += paths
    return files


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base")
    parser.add_argument("--actor")
    parser.add_argument("--branch")
    parser.add_argument("--require-changelog", action="store_true")
    args = parser.parse_args()
    policy = yaml.safe_load((ROOT / "policies/path-ownership.yaml").read_text(encoding="utf-8"))
    branch = args.branch or subprocess.run(
        ["git", "branch", "--show-current"], cwd=ROOT, check=False, capture_output=True, text=True
    ).stdout.strip()
    actor = resolve_actor(branch, args.actor or os.getenv("AGENT_ID"))
    if not actor:
        print("ERROR: branch inválida ou ator divergente; use agent|codex|human/<id>/<topic>.")
        return 1
    files = changed_files(args.base)
    if not files:
        print("OK: nenhum arquivo alterado para validar.")
        return 0
    if args.require_changelog and "CHANGELOG.md" not in files:
        print("ERROR: pull request deve atualizar CHANGELOG.md.")
        return 1
    rules = [*policy.get("agents", []), *policy.get("roles", [])]
    rule = next((item for item in rules if item["id"] == actor), None)
    if rule is None:
        print(f"ERROR: ator não registrado: {actor}")
        return 1
    denied = [path for path in files if not is_allowed(path, rule)]
    if denied:
        print(f"ERROR: {actor} não pode modificar: " + ", ".join(denied))
        return 1
    print(f"OK: {actor} autorizado para {len(files)} arquivo(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
