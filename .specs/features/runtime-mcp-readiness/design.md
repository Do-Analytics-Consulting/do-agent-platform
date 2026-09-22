# Runtime MCP readiness — design

**Status:** In progress

## Decisões

- O catálogo declara aliases, escopo e modo de preparação; o runtime não infere
  nomes equivalentes.
- A configuração efetiva do Codex define o estado; recibos são somente
  auditoria.
- MCP local sem login pode ser `ready`; Databricks com perfil sem autenticação
  é `configured-unverified`.
- Autenticação, tokens e testes de conectividade permanecem fora do runtime.

## Componentes

- `mcp/registry.yaml`: aliases, escopo e requisitos declarados.
- `plugins/do-agent/runtime/do_agent.py`: inventário, resolução e persistência
  de `mcp_details`.
- `tests/test_do_agent_runtime.py`: fixtures das configurações emitidas pelos
  quatro instaladores.
