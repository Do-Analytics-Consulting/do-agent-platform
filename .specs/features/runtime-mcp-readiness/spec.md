# Runtime MCP readiness

## Objetivo

Tornar o bootstrap determinístico em rede restrita e manter o contexto MCP fiel
ao estado instalado.

## Aceite

- O launcher não busca dependências no PyPI durante `plan`, `init` ou outros
  comandos normais; dependências ausentes falham antes de qualquer mutação.
- `jsonschema`, não usado pelo runtime, não é declarado como dependência.
- Após `install-mcp` bem-sucedido, `resolved-context.yaml` recalcula somente
  `mcp_details` a partir da configuração efetiva, sem inferir estado pelo recibo.
- `databricks-local` recebe o perfil `<client_id>-<environment>` no instalador.

## Fora do escopo

- Autenticar Databricks ou Fabric automaticamente.
- Alterar perfis, tokens ou configurações de outros projetos.
