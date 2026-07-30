#!/usr/bin/env python3
"""Render a concise repository tree without generated caches."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IGNORED = {".git", ".venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}


def render(path: Path, depth: int, prefix: str = "") -> list[str]:
    if depth < 0:
        return []
    children = sorted(
        (item for item in path.iterdir() if item.name not in IGNORED),
        key=lambda item: (item.is_file(), item.name.lower()),
    )
    lines: list[str] = []
    for index, child in enumerate(children):
        last = index == len(children) - 1
        lines.append(prefix + ("└── " if last else "├── ") + child.name)
        if child.is_dir() and depth:
            lines.extend(render(child, depth - 1, prefix + ("    " if last else "│   ")))
    return lines


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth", type=int, default=3)
    args = parser.parse_args()
    print(ROOT.name)
    print("\n".join(render(ROOT, args.depth)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
