# Runtime MCP readiness — validação

**Status:** Done
**Data:** 2026-09-22

## Evidência automatizada

- `tests/test_do_agent_runtime.py` cobre os aliases e os estados
  `configured-unverified`/`ready` da matriz de compatibilidade.
- Gates locais: `validate_all`, pytest, Ruff, mypy e varredura de segredos
  aprovados.

## UAT sanitizada

- Fonte governada dos kits: `mcp-kits` no commit
  `1bbb9664aac199575e878fce7364512cf1dd5e55`.
- `codex mcp list` confirmou os registros globais `fabric-local`,
  `powerbi-modeling-mcp` e `powerbi-report`; o projeto de teste confirmou o
  registro `databricks` em `.codex/config.toml`.
- Processos iniciados por `stdio`, sem chamada de ferramenta ou login:
  `@microsoft/fabric-mcp@1.4.0`,
  `@microsoft/powerbi-modeling-mcp@0.5.0-beta.13`,
  `powerbi-report` (kit pinado) e `databricks` (AI Dev Kit `v0.2.0`). Cada
  processo permaneceu ativo durante a checagem e foi encerrado em seguida.
- `resolve --capability databricks` retornou `databricks-local` como
  `configured-unverified`, conforme a matriz; nenhum valor de perfil,
  credencial ou token foi registrado.
