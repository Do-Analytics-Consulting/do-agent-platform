# External Integrations

## GitHub

**Uso:** obter snapshot da plataforma e distribuir o marketplace do plugin.
**Implementação:** `plugins/do-agent/runtime/do_agent.py` usa Git HTTPS e
registra repositório, ref e commit no resultado.
**Autenticação:** transporte Git local do responsável; plugin GitHub não é
tratado como credencial implícita.

## MCPs

**Uso:** Power BI, Fabric, Databricks e servidores futuros declarados no
`mcp/registry.yaml`.
**Implementação:** o runtime inspeciona apenas nomes de servidores e variáveis
de ambiente em configurações TOML/JSON.
**Autenticação:** environment-only; OAuth, tokens, perfis e conectividade não
são automatizados.

## Kits MCP

**Uso:** instalar MCP local após aprovação humana.
**Implementação:** o registry fixa fonte e commit; o runtime invoca somente o
entrypoint declarado e registra recibo sem segredos.

