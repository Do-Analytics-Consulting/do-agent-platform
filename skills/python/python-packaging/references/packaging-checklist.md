# Checklist de packaging Python

## pyproject.toml

- `[build-system]`: requisitos e backend para construir.
- `[project]`: nome, versão, `requires-python`, dependências, metadados e entry points públicos.
- `[tool]`: configuração de formatter, lint, testes e type checker.

## Evidência mínima

1. Build em ambiente limpo.
2. Inspeção do wheel e source distribution.
3. Instalação do artefato em ambiente novo e smoke test.
4. Registro de versão, hash e destino; publicação depende de aprovação.

## Fontes

- PyPA — writing pyproject.toml: https://packaging.python.org/en/latest/guides/writing-pyproject-toml/
- PEP 621: https://peps.python.org/pep-0621/
