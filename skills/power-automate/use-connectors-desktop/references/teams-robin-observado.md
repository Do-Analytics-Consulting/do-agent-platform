# Teams no PAD: Robin observado

Fonte: ação **Post message in a chat or channel** copiada pelo usuário do designer em 15/10/2026. Versão do PAD desta cópia não informada. IDs de conexão, chat e conta foram omitidos. Esta evidência comprova o formato exportado para **mensagem de texto em chat de grupo**; não comprova que uma definição gerada pelo MCP reabre, executa ou anexa uma imagem.

## Estrutura observada

```text
@@location: 'Chat em grupo'
@@'body/recipient': '<RÓTULO_DO_DESTINATÁRIO>'
@@'InputSchema:body': '<IDENTIFICADOR_DINÂMICO_DO_PAD>'
@@connectionDisplayName: '<ALIAS_DA_CONEXÃO>'
External.InvokeCloudConnector Connection: '<ID_INTERNO_DA_CONEXÃO>' ConnectorId: '/providers/Microsoft.PowerApps/apis/shared_teams' OperationId: 'PostMessageToConversation' @poster: $'''Flow bot''' @location: $'''Group chat''' @'body/recipient': $'''<ID_DO_CHAT>''' @'body/messageBody': $'''<MENSAGEM>''' @PostMessageToConversationResponse=> PostMessageToConversationResponse
```

O trecho copiado também contém `# [ControlRepository][PowerAutomateDesktop]` com `ControlRepositorySymbols` vazio, `ImageRepositorySymbol` e `ConnectionReferences`. A referência de conexão associa `ConnectorId`, `DisplayName`, `InternalId`, `LogicalName`, `ConnectionName` e `ConnectionDisplayName`; esses valores pertencem ao ambiente e à conta e não devem ser copiados para uma skill. Os marcadores acima documentam a estrutura, **não formam um bloco pronto para colagem**.

`@@location` traz um rótulo localizado, enquanto `@location` usa `Group chat`. `InputSchema:body` e os campos `body/*` dependem da escolha feita no designer. Não extrapolar este exemplo para canal, chat individual, cartão ou imagem. Para cada variante necessária, capturar um exemplar no PAD, sanitizar IDs e conta, gravar em fluxo descartável pelo MCP, confirmar abertura no designer e testar a execução no destino autorizado. Registrar cada resultado separadamente.

## Estado

| Variante | Export observada | Reabertura após MCP | Execução |
| --- | --- | --- | --- |
| Texto em chat de grupo | Sim | Pendente | Pendente |
| Texto em canal | Pendente | Pendente | Pendente |
| Captura de tela em chat/canal | Pendente | Pendente | Pendente |
