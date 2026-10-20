#!/usr/bin/env python3
"""Check relative Markdown links that point to repository files."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]]+\]\((?!https?://|mailto:|#)([^)]+)\)")
VENDORED_ROOTS = {
    Path("skills/databricks"),
    Path("skills/microsoft-fabric"),
    Path("skills/power-bi"),
}


def is_vendored(document: Path) -> bool:
    relative = document.relative_to(ROOT)
    return any(relative.is_relative_to(root) for root in VENDORED_ROOTS)


def main() -> int:
    errors: list[str] = []
    tracked = subprocess.run(
        ["git", "ls-files", "-z", "--", "*.md"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    for relative in filter(None, tracked.split("\0")):
        document = ROOT / relative
        # Upstream snapshots intentionally retain source-repository links. They
        # are not platform-authored links and their canonical target is recorded
        # in each skill's UPSTREAM.md.
        if is_vendored(document):
            continue
        for raw in LINK.findall(document.read_text(encoding="utf-8")):
            target = raw.split("#", 1)[0].strip().strip("<>")
            if target and not (document.parent / target).resolve().exists():
                errors.append(f"{document.relative_to(ROOT)} -> {raw}")
    if errors:
        print("\n".join(f"ERROR: link interno inválido {item}" for item in errors))
        return 1
    print("OK: links internos válidos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
