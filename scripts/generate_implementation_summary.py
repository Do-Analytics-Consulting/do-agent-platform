#!/usr/bin/env python3
"""Generate the auditable implementation summary and repository tree."""

from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
if not __package__:
    sys.path.insert(0, str(ROOT))

from scripts.render_tree import repository_tree  # noqa: E402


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
        for base in (ROOT / "agents", ROOT / "skills")
        for path in base.rglob("evaluations/*/cases.yaml")
        if not any(part == "_template" or part.endswith("_template") for part in path.parts)
    )
    tree_lines = repository_tree(3)
    (ROOT / "docs/repository-tree.txt").write_text("\n".join(tree_lines) + "\n", encoding="utf-8")
    lines = [
        "# Resumo da implementação",
        "",
        "## Resultado",
        "",
        f"- Versão: §{catalog['version']}§.",
        f"- Agentes: {len(catalog['agents'])}.",
        f"- Skills: {len(catalog['skills'])}.",
        f"- MCPs registrados: {len(catalog['mcps'])}.",
        "- Logos oficiais: 6 SVGs íntegros e versionados em §do-brand§.",
        "- Política padrão: escrita em PROD bloqueada.",
        "- Segredos devem permanecer fora dos artefatos versionados.",
        "",
        "Estado publicado, evidências e pendências: [status da plataforma](platform-status.md).",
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
        "- §security.yml§: Gitleaks CLI nos commits de Pull Requests, sem licença da Action.",
        "- §report.yml§: inventário da plataforma como artifact.",
        "",
        "## Inventário e gates",
        "",
        (
            f"- §validate_all.py§: {len(catalog['agents'])} agentes, "
            f"{len(catalog['skills'])} skills e {len(catalog['mcps'])} MCPs a validar."
        ),
        f"- §pytest§: {test_count} funções de teste versionadas; casos parametrizados são expandidos pelo runner.",
        (
            f"- §run_evaluations.py§: {evaluation_count:,} casos básicos definidos; "
            "o script valida formato; não comportamento."
        ).replace(",", "."),
        "- §ruff check .§, §mypy§, §scan_secrets.py§ e §check_links.py§: gates a executar antes da PR.",
        "",
        "## Riscos e premissas",
        "",
        "- MCP registrado não comprova instalação, autenticação ou operação no host; conferir o contexto resolvido.",
        "- A proteção de §main§ precisa ser ativada no provedor Git conforme §.github/branch-protection.md§.",
        "- Agentes §planned§ têm contrato funcional, mas precisam de evolução especializada antes do uso produtivo.",
        "- Este inventário gerado não comprova execução dos gates, deploy ou UAT operacional.",
    ]
    content = ("\n".join(lines) + "\n").replace("§", chr(96))
    (ROOT / "docs/implementation-summary.md").write_text(content, encoding="utf-8")
    print("OK: resumo e árvore gerados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
