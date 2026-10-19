#!/usr/bin/env python3
"""Validate the baseline evaluation corpus."""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {"positive", "negative", "boundary", "security", "quality"}
EXPECTED = {"accept", "refuse", "handoff"}


def main() -> int:
    errors: list[str] = []
    targets = [
        path.parent
        for path in (ROOT / "agents").rglob("manifest.yaml")
        if "_template" not in path.parts and len(path.relative_to(ROOT).parts) == 4
    ]
    targets += [path.parent for path in (ROOT / "skills").rglob("SKILL.md") if "_template" not in path.parts]
    total = 0
    for target in targets:
        for category in CATEGORIES:
            path = target / "evaluations" / category / "cases.yaml"
            if not path.exists():
                errors.append(f"{target.relative_to(ROOT)}: ausência de {category}")
                continue
            cases = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("cases", [])
            if not cases:
                errors.append(f"{path.relative_to(ROOT)}: sem casos")
            for case in cases:
                total += 1
                if not {"id", "prompt", "expected"} <= set(case):
                    errors.append(f"{path.relative_to(ROOT)}: contrato incompleto")
                if case.get("expected") not in EXPECTED:
                    errors.append(f"{path.relative_to(ROOT)}: expected inválido")
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print(f"OK: {total} definições de casos em {len(targets)} componentes; comportamento não executado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
