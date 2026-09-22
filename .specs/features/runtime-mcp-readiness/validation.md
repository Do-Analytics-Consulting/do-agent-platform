# Runtime MCP readiness — validação

## Evidência automatizada

- `tests/test_do_agent_runtime.py` cobre os aliases e os estados
  `configured-unverified`/`ready` da matriz de compatibilidade.
- Gates locais de 2026-09-22: `validate_all`, pytest, Ruff e mypy aprovados.

## UAT disponível

- A UAT anterior confirmou que os quatro kits locais instalaram, registraram e
  iniciaram sem login; a spec registra que a classificação posterior estava
  incorreta e foi corrigida no runtime.
- Em 2026-09-22, o responsável reportou validação bem-sucedida do plugin em
  uma segunda máquina.

## Evidência ainda necessária

Antes de alterar o status para `Done`, registrar para os quatro kits: comando
executado, commit do kit, saída sanitizada de `codex mcp list` e estado de
`resolve` conforme a matriz da spec.

