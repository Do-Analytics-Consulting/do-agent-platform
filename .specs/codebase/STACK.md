# Tech Stack

**Analisado:** 2026-09-22

## Core

- Linguagem: Python 3.12+.
- Empacotamento: setuptools; projeto sem pacote distribuído (`packages = []`).
- Dependências de runtime: PyYAML 6.x e jsonschema 4.x.
- Execução do plugin: PowerShell + `uv run --script` offline para o runtime
  Python.

## Testes e qualidade

- Testes: pytest 8–9; Pester para o preflight PowerShell.
- Lint: Ruff.
- Tipagem: mypy.
- Segurança: scanner local e Gitleaks em pull requests.

## Serviços e formatos

- Configuração e catálogo: YAML, JSON, TOML e JSON Schema.
- Integração de plataforma: GitHub via Git HTTPS; MCPs locais e remotos são
  declarados, nunca autenticados pelo runtime.

