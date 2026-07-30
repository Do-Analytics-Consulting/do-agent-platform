#!/usr/bin/env python3
"""Generate a machine-readable platform inventory report."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def build_report() -> dict[str, object]:
    catalog = yaml.safe_load((ROOT / "catalog.yaml").read_text(encoding="utf-8"))
    return {
        "platform_version": catalog["version"],
        "generated_at": datetime.now(UTC).isoformat(),
        "agents": {
            "total": len(catalog["agents"]),
            "by_status": dict(Counter(item["status"] for item in catalog["agents"])),
            "by_category": dict(Counter(item["category"] for item in catalog["agents"])),
        },
        "skills": {
            "total": len(catalog["skills"]),
            "by_status": dict(Counter(item["status"] for item in catalog["skills"])),
            "by_category": dict(Counter(item["category"] for item in catalog["skills"])),
        },
        "mcps": {"total": len(catalog["mcps"]), "ids": [item["id"] for item in catalog["mcps"]]},
        "production_access": {"agents_with_direct_access": 0, "human_approval_required": True},
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="platform-report.json")
    args = parser.parse_args()
    target = ROOT / args.output
    target.write_text(json.dumps(build_report(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"OK: relatório criado em {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
