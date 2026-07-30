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
    if len(parts) >= 3 and parts[0] == "agent":
        return parts[1]
    if len(parts) >= 3 and parts[0] == "human":
        return "platform-maintainer"
    if len(parts) >= 3 and parts[0] == "codex":
        return parts[1]
    return None


def changed_files(base: str | None) -> list[str]:
    override = os.getenv("CHANGED_FILES")
    if override is not None:
        return [item.strip().replace("\\", "/") for item in override.splitlines() if item.strip()]
    if not base:
        return []
    result = subprocess.run(
        ["git", "diff", "--name-only", f"{base}...HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return [item.strip().replace("\\", "/") for item in result.stdout.splitlines() if item.strip()]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base")
    parser.add_argument("--actor")
    args = parser.parse_args()
    policy = yaml.safe_load((ROOT / "policies/path-ownership.yaml").read_text(encoding="utf-8"))
    branch = subprocess.run(
        ["git", "branch", "--show-current"],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    ).stdout.strip()
    actor = args.actor or os.getenv("AGENT_ID") or actor_from_branch(branch)
    files = changed_files(args.base)
    if not files:
        print("OK: nenhum arquivo alterado para validar.")
        return 0
    if not actor:
        print("ERROR: defina AGENT_ID ou use branch agent/<id>/<topic>.")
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
