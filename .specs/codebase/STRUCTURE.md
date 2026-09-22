# Project Structure

```text
do-agent-platform/
├── agents/          contratos por domínio
├── skills/          procedimentos reutilizáveis
├── mcp/             registry e perfis MCP
├── plugins/do-agent/ plugin e runtime
├── adapters/        descoberta por evidência
├── policies/        regras bloqueantes
├── contracts/       schemas de artefatos
├── scripts/         gates locais
├── tests/           testes Python
├── templates/       base de projetos cliente
├── docs/            operação e arquitetura
└── .specs/          memória TLC
```

## Onde as mudanças vivem

- Nova capability: agente, skills, catálogo, adapter, template e testes.
- Alteração de bootstrap: `plugins/do-agent/runtime/` e
  `tests/test_do_agent_runtime.py`.
- Política: `policies/` e contratos associados; exige revisão de ownership.
- Evidência e planejamento: `.specs/`.

