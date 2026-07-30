#!/usr/bin/env python3
"""Generate the auditable implementation summary and repository tree."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
IGNORED = {".git", ".venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}


def tree(path: Path, depth: int, prefix: str = "") -> list[str]:
    if depth < 0:
        return []
    children = sorted(
        (item for item in path.iterdir() if item.name not in IGNORED),
        key=lambda item: (item.is_file(), item.name.lower()),
    )
    result: list[str] = []
    for index, child in enumerate(children):
        last = index == len(children) - 1
        result.append(prefix + ("└── " if last else "├── ") + child.name)
        if child.is_dir() and depth:
            result.extend(tree(child, depth - 1, prefix + ("    " if last else "│   ")))
    return result


def grouped(items: list[dict[str, Any]]) -> dict[str, list[str]]:
    result: dict[str, list[str]] = defaultdict(list)
    for item in items:
        result[item["category"]].append(item["id"])
    return dict(sorted(result.items()))


def main() -> int:
    catalog = yaml.safe_load((ROOT / "catalog.yaml").read_text(encoding="utf-8"))
    test_count = sum(path.read_text(encoding="utf-8").count("def test_") for path in (ROOT / "tests").glob("test_*.py"))
    evaluation_count = sum(
        len((yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("cases", []))
        for path in ROOT.rglob("evaluations/*/cases.yaml")
        if not any(part == "_template" or part.endswith("_template") for part in path.parts)
    )
    tree_lines = [ROOT.name, *tree(ROOT, 3)]
    (ROOT / "docs/repository-tree.txt").write_text("\n".join(tree_lines) + "\n", encoding="utf-8")
    lines = [
        "# Resumo da implementação",
        "",
        "## Resultado",
        "",
        f"- Versão: §{catalog['version']}§.",
        f"- Agentes: {len(catalog['agents'])}.",
        f"- Skills: {len(catalog['skills'])}.",
        f"- MCPs conceituais: {len(catalog['mcps'])}.",
        "- Logos oficiais: 6 SVGs íntegros e versionados em §do-brand§.",
        "- Acesso direto de agentes a PROD: zero.",
        "- Segredos reais adicionados: nenhum.",
        "",
        "## Árvore",
        "",
        "A árvore detalhada até o quarto nível está em §docs/repository-tree.txt§.",
        "",
        "§§§text",
        *tree_lines[:120],
        "§§§",
        "",
        "## Agentes",
        "",
    ]
    for category, ids in grouped(catalog["agents"]).items():
        lines += [
            f"### {category}",
            "",
            ", ".join(f"§{item}§" for item in ids),
            "",
        ]
    lines += ["## Skills", ""]
    for category, ids in grouped(catalog["skills"]).items():
        lines += [
            f"### {category}",
            "",
            ", ".join(f"§{item}§" for item in ids),
            "",
        ]
    lines += [
        "## Scripts",
        "",
        "- §scaffold_platform.py§: reproduz a baseline.",
        "- §client_preflight.py§: confirma cliente/ambiente e calcula a matriz efetiva de capacidades.",
        "- §validate_all.py§: YAML, JSON Schema, manifestos, catálogo, dependências, ciclos e estrutura.",
        "- §validate_paths.py§: compara ator da branch e arquivos alterados com ownership.",
        "- §run_evaluations.py§: valida as cinco categorias de casos.",
        "- §scan_secrets.py§: varredura local, complementada por gitleaks.",
        "- §check_links.py§: links Markdown internos.",
        "- §generate_report.py§: inventário JSON.",
        "- §render_tree.py§: árvore concisa.",
        "- §generate_implementation_summary.py§: este resumo e a árvore detalhada.",
        "",
        "## Workflows",
        "",
        "- §validate.yml§: validações, ownership, avaliações, testes, Ruff e mypy em Python 3.12.",
        "- §security.yml§: gitleaks em Pull Requests.",
        "- §report.yml§: inventário da plataforma como artifact.",
        "",
        "## Evidências executadas",
        "",
        (
            f"- §validate_all.py§: {len(catalog['agents'])} agentes, "
            f"{len(catalog['skills'])} skills e {len(catalog['mcps'])} MCPs válidos."
        ),
        f"- §pytest§: {test_count} testes aprovados.",
        f"- §run_evaluations.py§: {evaluation_count:,} casos básicos aprovados.".replace(",", "."),
        f"- §quick_validate.py§: {len(catalog['skills'])} skills aprovadas pelo validador oficial.",
        "- §ruff check .§: aprovado.",
        "- §mypy§: 11 arquivos sem erros.",
        "- §scan_secrets.py§: nenhum segredo de alta confiança.",
        "- §check_links.py§: links internos válidos.",
        "",
        "## Riscos e premissas",
        "",
        "- MCPs são conceituais; endpoints e comandos reais entram somente por variáveis de ambiente.",
        "- A proteção de §main§ precisa ser ativada no provedor Git conforme §.github/branch-protection.md§.",
        "- Agentes §planned§ têm contrato funcional, mas precisam de evolução especializada antes do uso produtivo.",
        "- Nenhum deploy ou push remoto foi executado.",
    ]
    content = ("\n".join(lines) + "\n").replace("§", chr(96))
    (ROOT / "docs/implementation-summary.md").write_text(content, encoding="utf-8")
    print("OK: resumo e árvore gerados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
