# Design — Machine Readiness

**Status:** Done

## Decisões

- A primeira entrega atende somente Windows e usa `winget` como único canal
  de instalação de runtime-base.
- O preflight é PowerShell e fica no plugin, pois precisa executar antes de
  Python e `uv` estarem disponíveis.
- A instalação é uma operação local assistida: detecção e plano são somente
  leitura; `winget install` requer aprovação exata para uma dependência da
  allowlist.
- O catálogo MCP declara requisitos por servidor. O launcher mantém apenas
  os requisitos mínimos para iniciar o próprio runtime.

## Componentes

```text
Agente / skill Do Agent
        |
        v
runtime/machine-readiness.ps1
  check -> plano estruturado, sem mutação
  install -> winget allowlist, aprovação exata
        |
        +--> launcher do-agent.ps1 (uv + Python)
        |
        +--> mcp/registry.yaml (requisitos por MCP)
                    |
                    v
              install-mcp / kit governado
```

### Preflight PowerShell

`machine-readiness.ps1` recebe um modo de verificação e uma lista opcional de
dependências. Para Python, ele reutiliza a precedência do launcher
(`DO_AGENT_PYTHON`, runtime do Codex e `PATH`); para os demais comandos, usa
`Get-Command`. O check executa somente consultas de versão e inclui `winget`
na saída apenas quando uma dependência instalável está pendente. O modo de
instalação aceita somente IDs internos (`python`, `uv`, `git`, `nodejs`) e
valida a relação com a allowlist antes de chamar `winget`.

### Launcher

`do-agent.ps1` encaminha o comando de readiness ao preflight antes de exigir
`uv`. Para comandos normais, continua usando o runtime offline já existente.
Assim, uma máquina sem `uv` recebe diagnóstico útil em vez de uma exceção
crua.

### Catálogo e runtime Python

`mcp/registry.yaml` ganha metadados de `machine_requirements`. O runtime inclui
essas pendências em `mcp_details`, mas não instala nada por conta própria. A
skill orquestra: consulta, explica, obtém aprovação e solicita a operação
exata no preflight antes de `install-mcp`.

### Segurança e retomada

O preflight não persiste inventário. A operação de instalação não faz login,
não usa URLs arbitrárias, não altera PATH e não tenta elevação. Após o
comando `winget`, uma nova verificação é obrigatória. Se a sessão atual não
enxergar o executável, o agente orienta abrir nova tarefa/terminal e não
assume sucesso.

## Riscos e mitigação

| Risco | Mitigação |
| --- | --- |
| `winget` ausente ou bloqueado | estado bloqueado e instrução manual; sem fallback remoto |
| PATH ainda não atualizado | recheck explícito e retomada somente em nova sessão quando necessário |
| pacote errado | allowlist de IDs internos e package IDs versionados na implementação |
| mistura de dependência e autenticação | readiness não executa login e mantém `needs-auth` separado |
| dados de host persistidos | saída efêmera; nenhum arquivo em `.ai/` |
