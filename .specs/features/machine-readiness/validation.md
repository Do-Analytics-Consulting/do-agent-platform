# Validação — Machine Readiness

## Evidências automatizadas

| Verificação | Resultado |
| --- | --- |
| `pytest -q` | aprovado (suíte completa) |
| `Invoke-Pester ...MachineReadiness.Tests.ps1` | 7 aprovados, 0 falhas |
| `quick_validate.py plugins/do-agent/skills/do-agent-bootstrap` | skill válida |
| `git diff --check` | aprovado |

Os testes PowerShell cobrem comando ausente, versão Node incompatível, versão
não verificável, ID não permitido, aprovação divergente, `winget` ausente e
revalidação após instalação simulada.

## Evidência em máquina local

`do-agent.ps1 readiness check` foi executado antes do runtime Python e
identificou Python 3.13, uv, Git, Node 25, npx e winget como `ready`. A chamada
foi somente leitura: não acionou `winget`, rede, login ou configuração MCP.

Também foi executado um check restrito a `nodejs,npx`, com ambos em estado
`ready` e Node acima da versão mínima 18.

## Limites deliberados

- Nenhum `winget install` real foi executado nesta validação; a instalação é
  coberta por simulação para não alterar a máquina de teste.
- Login Databricks/Fabric, credenciais e conectividade de serviço continuam
  fora do escopo e não foram testados.
- O primeiro release atende somente Windows com `winget` disponível.
