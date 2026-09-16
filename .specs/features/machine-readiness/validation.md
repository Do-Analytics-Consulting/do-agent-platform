# Validação — Machine Readiness

## Evidências automatizadas

| Verificação | Resultado |
| --- | --- |
| `pytest -q` | aprovado (suíte completa) |
| `Invoke-Pester ...MachineReadiness.Tests.ps1` | 12 aprovados, 0 falhas |
| `quick_validate.py plugins/do-agent/skills/do-agent-bootstrap` | skill válida |
| `git diff --check` | aprovado |

Os testes PowerShell cobrem comando ausente, Python empacotado pelo Codex,
precedência de `DO_AGENT_PYTHON`, `winget` condicional, versão Node
incompatível, versão não verificável, ID não permitido, aprovação divergente,
`winget` ausente na instalação e revalidação após instalação simulada.

## Evidência em máquina local

`do-agent.ps1 readiness check` foi executado antes do runtime Python e
identificou o Python 3.12.14 empacotado pelo Codex, uv, Git, Node 25 e npx como
`ready`. Como nenhuma instalação era necessária, `winget` ausente no `PATH`
não integrou a saída nem bloqueou o fluxo. A chamada foi somente leitura: não
acionou `winget`, rede, login ou configuração MCP.

Também foi executado um check restrito a `nodejs,npx`, com ambos em estado
`ready` e Node acima da versão mínima 18.

## Limites deliberados

- Nenhum `winget install` real foi executado nesta validação; a instalação é
  coberta por simulação para não alterar a máquina de teste.
- Login Databricks/Fabric, credenciais e conectividade de serviço continuam
  fora do escopo e não foram testados.
- O primeiro release atende somente Windows; instalações assistidas exigem
  `winget` disponível.
