# MCP Power Platform

Servidores: `dataverse` e `flowagent`. O `flowagent` é fornecido pelo [plugin oficial Power Automate](https://github.com/microsoft/power-platform-skills/tree/main/plugins/power-automate) da Microsoft, instalado uma vez na máquina pelo Codex CLI e selecionado apenas para projetos cuja capability Power Automate foi confirmada. A versão 3.2.1 foi testada; o catálogo não fixa um commit do marketplace.

Antes de instalar, conferir `codex plugin list` e `codex mcp list`. O procedimento de instalação e autenticação fica em `skills/power-automate/design-flow-cloud/references/plugin-oficial-codex.md`. A instalação pede aprovação explícita; nenhum segredo ou token pertence ao projeto.

O `resolve` lê somente o registro MCP: pode indicar `needs-install` ou `ready`, mas `ready` significa alias configurado, não processo inicializado. Um registro pode permanecer após a desinstalação do plugin. Conferir plugin, bundle `server/mcp.mjs`, ferramentas numa sessão nova, chamada somente leitura, identidade Azure CLI, identidade MSAL/conexões e ambiente antes de criar ou executar um fluxo. A autorização de escrita continua separada.
