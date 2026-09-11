#!/usr/bin/env python3
"""Render the repository tree from the files Git tracks."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TreeError(RuntimeError):
    """Raised when the tracked file list cannot be read."""


def tracked_paths() -> list[tuple[str, ...]]:
    """List versioned files plus new ones Git would accept, honouring .gitignore."""
    try:
        listed = subprocess.run(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        deleted = subprocess.run(
            ["git", "ls-files", "--deleted"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise TreeError(f"não foi possível listar os arquivos versionados: {exc}") from exc
    deleted_paths = set(deleted.stdout.splitlines())
    return [tuple(line.split("/")) for line in listed.stdout.splitlines() if line and line not in deleted_paths]


def build(paths: list[tuple[str, ...]]) -> dict:
    root: dict = {}
    for parts in paths:
        node = root
        for part in parts:
            node = node.setdefault(part, {})
    return root


def render(node: dict, depth: int, prefix: str = "") -> list[str]:
    if depth < 0:
        return []
    children = sorted(node.items(), key=lambda item: (not item[1], item[0].lower()))
    lines: list[str] = []
    for index, (name, child) in enumerate(children):
        last = index == len(children) - 1
        lines.append(prefix + ("└── " if last else "├── ") + name)
        if child and depth:
            lines.extend(render(child, depth - 1, prefix + ("    " if last else "│   ")))
    return lines


def repository_tree(depth: int) -> list[str]:
    return [ROOT.name, *render(build(tracked_paths()), depth)]


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth", type=int, default=3)
    args = parser.parse_args()
    print("\n".join(repository_tree(args.depth)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
