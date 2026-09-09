# MCP Databricks

Servidores: databricks, databricks-local. Configuração por ambiente.

Origem do kit local ([mcp-kits](https://github.com/Do-Analytics-Consulting/mcp-kits)): `databricks-local` → `databricks-mcp`.

`databricks-local` roda por projeto (grava `.mcp.json` na raiz do repo cliente, não config global de IDE) e precisa de 2 variáveis de ambiente, diferente do padrão 1-var dos demais servers: `DATABRICKS_LOCAL_COMMAND` (comando/caminho do processo) e `DATABRICKS_LOCAL_PROFILE` (nome do perfil Databricks CLI autenticado localmente via `databricks auth login --profile`).
