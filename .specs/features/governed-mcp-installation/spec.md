# Instalação governada de kits MCP

**Status:** In progress

## Objetivo

Permitir que o orquestrador instale, somente após aprovação explícita, um kit MCP local declarado pela plataforma. A instalação deve usar fonte e versão governadas, registrar somente configuração não sensível do projeto e permitir remoção segura dos arquivos criados.

## Requisitos

- **INS-01:** o catálogo deve declarar para cada MCP local instalável o repositório, ref imutável, kit e procedimento de instalação permitido.
- **INS-02:** `install-mcp` deve exigir `--server` e `--approve-install` com mesmo ID; sem ambos, só produz plano ou bloqueia.
- **INS-03:** o runtime deve aceitar somente MCP `active`, local, com `managed-local-kit` e metadata de instalação completa.
- **INS-04:** o plano deve mostrar fonte, commit resolvido, kit, arquivos previstos e variáveis por nome; nunca valores, tokens ou perfis.
- **INS-05:** após aprovação, o runtime baixa fonte governada e executa somente o procedimento declarado.
- **INS-06:** o catálogo declara o escopo `global` ou `project`; o plano expõe o escopo e o efeito antes da aprovação. Login, credenciais e valores de configuração nunca são recebidos, registrados ou exibidos pelo runtime.
- **INS-07:** `uninstall-mcp` remove somente artefatos registrados pelo runtime para aquele servidor; arquivos não gerados bloqueiam remoção automática.
- **INS-08:** falha de download, verificação ou escrita não registra recibo. Efeitos parciais produzidos pelo script do kit devem ser corrigidos pelo procedimento do próprio kit; o runtime informa a etapa que falhou.

## Aceite

- `databricks-local` e `power-bi-report-local` geram plano com kit, commit e arquivos.
- Aprovação ausente ou ID divergente não altera projeto nem baixa fonte.
- Instalação de fixture governada cria `.mcp.json` sem segredo e contexto resolvido com estado atualizado.
- Instalação global aponta para cache persistente local, não para diretório temporário.
- Fabric Core e MCPs sem metadata de instalação são bloqueados.
- Remoção só remove artefatos registrados; arquivo alterado manualmente é preservado e bloqueia rollback.

## Evidência de validação (2026-09-14)

O commit `1bbb9664aac199575e878fce7364512cf1dd5e55` fornece instaladores globais para Power BI/Fabric e um instalador por projeto para Databricks. O runtime fixa somente a fonte do kit e requer aprovação explícita antes de executar seu entrypoint.

Efeitos transitivos declarados pelos próprios kits continuam visíveis no plano: dependências de linguagem, extensões, login ou repositórios upstream podem ser exigidos por cada MCP. O runtime não fornece credenciais nem registra esses valores.

O comando não instala MCP remoto e não implementa remoção automática de configuração global compartilhada:

- `powerbi_modeling_mcp`, `powerbi_report_mcp` e `fabric_local_mcp` alteram configurações globais de IDE/Codex.
- `powerbi_report_mcp` clona um repositório externo não fixado e executa `npm install`.
- `databricks-mcp` clona/atualiza `ai-dev-kit` sem ref imutável e pode criar configurações para vários clientes.
- `fabric_local_mcp` pode instalar Azure CLI e inicia `az login`.

`uninstall-mcp` continua bloqueado até existir contrato reversível por kit.

## Fora do escopo

- OAuth, login, tokens, perfis autenticados e configuração global.
- Instalação de MCP remoto.
- Execução de comandos não declarados no catálogo.
