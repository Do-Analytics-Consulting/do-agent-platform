# MCP Microsoft Fabric

Servidores: `fabric-local`, `fabric-core`. Configuracao por ambiente.

Origem dos kits publicados: [mcp-kits](https://github.com/Do-Analytics-Consulting/mcp-kits).

- `fabric-local` -> `fabric_local_mcp`: processo local para desenvolvimento Fabric, documentacao de API e operacoes OneLake. O kit registra o comando em clientes MCP compativeis; a identidade Microsoft Entra e autenticada localmente, sem token no repositorio.
- `fabric-core` -> `fabric_core_mcp`: endpoint remoto `https://api.fabric.microsoft.com/v1/mcp/core` para workspaces, itens, permissoes e pastas. O cliente executa OAuth 2.0 com Microsoft Entra e o escopo `https://api.fabric.microsoft.com/.default`.

Os dois servidores respeitam as permissoes Fabric do usuario. Use menor privilegio e mantenha aprovacao de ferramentas habilitada para operacoes de escrita.
