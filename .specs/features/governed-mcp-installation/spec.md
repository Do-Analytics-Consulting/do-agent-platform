# Instalação governada de kits MCP

**Status:** Blocked — contrato do kit ausente

## Objetivo

Permitir que o orquestrador instale, somente após aprovação explícita, um kit MCP local declarado pela plataforma. A instalação deve usar fonte e versão governadas, registrar somente configuração não sensível do projeto e permitir remoção segura dos arquivos criados.

## Requisitos

- **INS-01:** o catálogo deve declarar para cada MCP local instalável o repositório, ref imutável, kit e procedimento de instalação permitido.
- **INS-02:** `install-mcp` deve exigir `--server` e `--approve-install` com mesmo ID; sem ambos, só produz plano ou bloqueia.
- **INS-03:** o runtime deve aceitar somente MCP `active`, local, com `managed-local-kit` e metadata de instalação completa.
- **INS-04:** o plano deve mostrar fonte, commit resolvido, kit, arquivos previstos e variáveis por nome; nunca valores, tokens ou perfis.
- **INS-05:** após aprovação, o runtime baixa fonte governada, executa somente procedimento declarado e grava `.mcp.json` sem credenciais.
- **INS-06:** OAuth, login, escrita de segredos, configuração global de IDE e MCP remoto permanecem fora do comando.
- **INS-07:** `uninstall-mcp` remove somente artefatos registrados pelo runtime para aquele servidor; arquivos não gerados bloqueiam remoção automática.
- **INS-08:** falha de download, verificação, instalação ou escrita não deixa configuração parcial; o erro identifica etapa segura para correção.

## Aceite

- `databricks-local` e `power-bi-report-local` geram plano com kit, commit e arquivos.
- Aprovação ausente ou ID divergente não altera projeto nem baixa fonte.
- Instalação de fixture governada cria `.mcp.json` sem segredo e contexto resolvido com estado atualizado.
- Fabric Core e MCPs sem metadata de instalação são bloqueados.
- Remoção só remove artefatos registrados; arquivo alterado manualmente é preservado e bloqueia rollback.

## Evidência de bloqueio (2026-09-14)

O commit `9fd8d9bf088f805b60aa9414d8cecbf23daf8893` de `Do-Analytics-Consulting/mcp-kits` não fornece procedimento compatível com INS-05 e INS-06:

- `powerbi_modeling_mcp`, `powerbi_report_mcp` e `fabric_local_mcp` alteram configurações globais de IDE/Codex.
- `powerbi_report_mcp` clona um repositório externo não fixado e executa `npm install`.
- `databricks-mcp` clona/atualiza `ai-dev-kit` sem ref imutável e pode criar configurações para vários clientes.
- `fabric_local_mcp` pode instalar Azure CLI e inicia `az login`.

O runtime permanece em modo de plano/bloqueio até o repositório de kits publicar um manifesto versionado e um entrypoint por projeto que satisfaçam este contrato.

## Fora do escopo

- OAuth, login, tokens, perfis autenticados e configuração global.
- Instalação de MCP remoto.
- Execução de comandos não declarados no catálogo.
