---
name: use-connectors-desktop
description: Desenha ações de conectores cloud dentro do Power Automate Desktop com Robin exportado, referências de conexão sanitizadas e validação por operação.
---

# Use Connectors Desktop

Use com `design-flow-desktop` quando uma ação PAD chamar Teams, Outlook, SharePoint, Dataverse ou outro conector cloud.

## Procedimento

1. Identificar conector, operação, destino, dados e política do ambiente. O [catálogo de conectores](../design-flow-desktop/references/catalogs/pad-connectors/INDEX.md) mostra nomes e parâmetros possíveis; não fornece por si a sintaxe Robin ou prova que a operação está disponível no PAD instalado.
2. Obter um exemplar da operação em fluxo autorizado ou exportação do PAD. Conferir `External.InvokeCloudConnector`, linhas `@@`, parâmetros `@...` e `ConnectionReferences`. Registrar versão do PAD e estado: exportado, reaberto após gravação pelo MCP e executado.
3. Sanitizar identificadores de conexão, conta, equipe, chat, canal e conteúdo antes de registrar o exemplar. Preservar a estrutura dos campos dinâmicos; seus esquemas podem mudar quando o destino ou modo de postagem muda. O [exemplo Teams](references/teams-robin-observado.md) cobre somente texto em chat de grupo.
4. No fluxo do usuário, vincular uma conexão autorizada e preencher parâmetros com placeholders até conhecer o destino. O `design-flow-desktop` coordena prévia e gravação pelo MCP para fluxo existente autorizado.
5. Confirmar abertura no PAD. Executar apenas no destino de teste autorizado e registrar resposta, efeitos e eventual falha de conexão. Não inferir suporte a imagem, anexo ou canal a partir de um exemplo de texto em chat.

## Limites

Identidade do Azure CLI usada pelo MCP para editar Dataverse não substitui a conexão usada pela ação PAD em execução. Não gravar segredos, IDs de usuário ou referências reais de conexão na skill. Não executar em PROD.
