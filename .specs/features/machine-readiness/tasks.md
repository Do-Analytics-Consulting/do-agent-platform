# Tasks — Machine Readiness

**Status:** Done

## T1 — Criar o preflight Windows

- **Requisitos:** MR-01, MR-02, MR-06, MR-08, MR-09
- **Onde:** `plugins/do-agent/runtime/machine-readiness.ps1`
- **Fazer:** Implementar check JSON para Python, uv, Git, Node e npx; criar
  allowlist e modo de instalação com aprovação exata.
- **Pronto quando:** nenhum modo de check escreve ou usa rede; install recusa
  IDs desconhecidos e ausência de `winget`.
- **Testes:** Pester com comandos simulados.

## T2 — Integrar o launcher antes do uv

- **Requisitos:** MR-01, MR-07
- **Onde:** `plugins/do-agent/runtime/do-agent.ps1`
- **Fazer:** Encaminhar `readiness check` e `readiness install` ao preflight
  antes da resolução de uv/Python; preservar comandos normais offline.
- **Pronto quando:** máquina sem uv consegue consultar readiness sem exceção
  do runtime.
- **Testes:** teste estático e execução PowerShell com fixtures.

## T3 — Declarar pré-requisitos no catálogo MCP

- **Requisitos:** MR-03, MR-07
- **Onde:** `mcp/registry.yaml`, `plugins/do-agent/runtime/do_agent.py`
- **Fazer:** Declarar dependências por MCP e incluí-las nos detalhes de
  readiness sem inferir instalação ou autenticação.
- **Pronto quando:** `resolve` mostra dependências necessárias para cada MCP
  local selecionado.
- **Testes:** pytest de `mcp_details`.

## T4 — Guiar o agente

- **Requisitos:** MR-04, MR-05, MR-10
- **Onde:** `plugins/do-agent/skills/do-agent-bootstrap/SKILL.md`, docs do
  plugin.
- **Fazer:** Exigir check antes de setup/install-mcp e definir a mensagem de
  plano/aprovação granular.
- **Pronto quando:** a instrução não permite instalar runtime-base sem uma
  autorização explícita e identificável.
- **Testes:** validação de skill e revisão textual.

## T5 — Cobertura e evidência

- **Requisitos:** MR-01 a MR-10
- **Onde:** testes PowerShell/Python e
  `.specs/features/machine-readiness/validation.md`
- **Fazer:** Cobrir os estados definidos e documentar a execução manual em
  máquina limpa ou perfil de teste.
- **Pronto quando:** testes focados passam; UAT mostra check, aprovação,
  instalação simulada/recheck e bloqueio de autenticação separado.

## T6 — Distribuir

- **Requisitos:** MR-10
- **Onde:** manifesto do plugin, README e PR
- **Fazer:** Atualizar cachebuster, validar o plugin, abrir PR e reinstalar
  após merge.
- **Pronto quando:** uma nova tarefa carrega a skill e o runtime atualizados.

## T7 — Corrigir falsos bloqueios do preflight

- **Requisitos:** MR-01, MR-06, MR-10
- **Onde:** preflight PowerShell, testes e documentação da feature.
- **Fazer:** reconhecer o Python efetivamente selecionado pelo launcher e
  consultar `winget` somente quando houver dependência instalável pendente.
- **Pronto quando:** máquina com Python do Codex e sem `winget` pode prosseguir
  se os demais requisitos estiverem prontos; uma instalação continua bloqueada
  sem `winget`.
- **Testes:** Pester e execução real de `readiness check`.
- **Status:** concluído.
