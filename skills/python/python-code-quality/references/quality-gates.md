# Gates de qualidade Python

## Ordem de execução

1. Formate e faça lint no escopo alterado.
2. Execute testes relevantes.
3. Rode análise de tipos se o projeto a adota.
4. Faça revisão do diff, incluindo arquivos gerados e configurações.

## Guardrails

- Prefira configuração central em `pyproject.toml`.
- Não use `noqa`, `type: ignore` ou exclusões amplas sem causa, escopo e data de remoção.
- Trate regras novas em repositório legado como migração: estabeleça baseline e reduza-o incrementalmente.

## Fontes

- Ruff: https://docs.astral.sh/ruff/
- PEP 8: https://peps.python.org/pep-0008/
- Mypy: https://mypy.readthedocs.io/en/stable/
