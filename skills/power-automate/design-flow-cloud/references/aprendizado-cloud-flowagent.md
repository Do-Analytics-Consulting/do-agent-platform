# Aprendizado validado: autoria de Cloud Flow com FlowAgent MCP

Registro em 2026-10-09. Aplicável à prototipação em ambiente autorizado. Os nomes de ferramentas e limites observados devem ser conferidos na versão instalada antes de reutilizar.

## Resultado observado

- O usuário validou no Power Automate dois fluxos cloud criados pelo agente: (1) gatilho manual seguido de Compose; (2) gatilho manual com `titulo` e `prioridade`, variável de mensagem, condição para prioridade urgente e uma ação de postagem no Teams com destinatário placeholder.
- Os fluxos foram criados em estado `Stopped`. A validação do usuário confirma a estrutura no designer; não comprova execução ponta a ponta, entrega da mensagem ou funcionamento após substituir o destino.
- No segundo fluxo, `validate_flow` aprovou a definição e `preflight_flow` indicou conexão Teams pronta. Esses retornos são verificações prévias, não substituem um teste de execução.

## Autenticação que funcionou nesta sessão

No Windows, a tentativa inicial reutilizou uma conta incorreta. Após sair dessa sessão, o login por device code foi aceito como autenticação, mas bloqueado pela política de acesso condicional da organização. O caminho que funcionou foi abrir o login interativo no navegador pela Azure CLI, desabilitando o broker WAM apenas no processo do terminal e a experiência de seleção de assinatura:

```powershell
$env:AZURE_CORE_ENABLE_BROKER_ON_WINDOWS = 'false'
$env:AZURE_CORE_LOGIN_EXPERIENCE_V2 = 'off'
az login
az account show --query user.name -o tsv
az account get-access-token --resource https://service.flow.microsoft.com --query expiresOn -o tsv
```

No navegador, selecionar a conta autorizada e inserir a credencial somente na tela da Microsoft. Conferir que `az account show` aponta para a conta esperada e que a consulta de expiração do token retorna uma data; não imprimir nem persistir o token. Depois, confirmar a identidade e o acesso no FlowAgent MCP com uma consulta de ambientes. A sessão do MCP pode manter identidade própria: conferir sua conta ativa se ela divergir da Azure CLI. As duas variáveis acima foram uma solução observada neste Windows, não uma exigência universal do plugin.

Em um novo teste após `az logout --username <conta ativa>`, o navegador abriu, mas `az login` saiu com erro porque a conta não tinha assinatura Azure acessível. A própria Azure CLI indicou `az login --allow-no-subscriptions`; repetindo com as mesmas variáveis acima e essa opção, o login concluiu e `doctor` passou nas nove verificações. Usar essa opção apenas quando a conta tem acesso ao tenant/Power Automate sem assinatura Azure, e sempre verificar o acesso efetivo com `doctor`. O logout da Azure CLI não limpou a sessão MSAL separada de Connectivity.

Teste com cache limpo: `reconnect` limpou os tokens FlowAgent e Connectivity; `list_accounts` passou de uma conta em cache para zero, sem identidade efetiva. Depois de encerrar a conta Azure CLI ativa, `az login --allow-no-subscriptions` restaurou a sessão Azure. Uma consulta somente leitura de conexões Teams restaurou a identidade MSAL; `list_accounts` mostrou uma conta efetiva sem divergência e `doctor` passou nas nove verificações. Isso valida a aquisição das duas sessões a partir dos caches locais vazios; o navegador ainda podia ter SSO, portanto não comprova digitação de credencial do zero.

## Procedimento reproduzível

1. Confirmar ambiente, comportamento, entradas, destino e nível de autorização. Usar o ambiente default apenas quando explicitamente escolhido; não inferir que ele é de desenvolvimento.
2. Listar ambientes e fluxos cloud. A listagem do ambiente não garante que as operações nele estejam disponíveis. No teste, um ambiente Teams apareceu na lista, mas a consulta falhou porque sua organização Dynamics estava desabilitada.
3. Inspecionar as operações e os conectores antes de escrever a definição. Para Teams, `get_connector` com `PostMessageToConversation` e `get_operation_details` mostraram ação `OpenApiConnection` e parâmetros obrigatórios `poster`, `location` e `body`. Não deduzir a assinatura de uma ação pelo nome exibido no designer.
4. Consultar conexões filtrando pelo conector necessário, por exemplo `shared_teams`, e selecionar uma conexão autorizada e conectada. Não gravar IDs de conexão, contas ou tokens na skill nem em exemplos versionados.
5. Para um teste manual, usar gatilho de botão. Estruturar entradas, condição e ações com nomes claros. Na postagem em chat, a combinação testada foi `poster: Flow bot`, `location: Chat with Flow bot`, `body/recipient` como placeholder e `body/messageBody` com a mensagem gerada. Para canal, confirmar e configurar equipe e canal em vez de reaproveitar os parâmetros de chat.
6. Usar um destino explicitamente substituível, como `substituir.destinatario@exemplo.invalid`. Validar a definição, executar preflight, criar em `Stopped` e reler o fluxo salvo. Após o humano definir o destino e as conexões, testar uma execução controlada e conferir histórico, conteúdo e destinatário antes de habilitar.

## Limites encontrados

- `list_flows` declarou aceitar `top` até 500, mas a API recusou 500 (`InvalidTopInQueryString`); `top: 50` funcionou. Tratar uma página cheia como possivelmente incompleta e usar paginação quando disponível.
- `list_connections` sem filtro excedeu o tamanho de resposta (`ResponseTooLarge`); filtrar por `shared_teams` resolveu a descoberta necessária.
- Fluxos desktop e cloud têm operações distintas. A capability de desktop do plugin usada nesta sessão permitiu listar e executar fluxos, não criar ações PAD; não prometer autoria desktop via esse MCP.
- Autenticação e política corporativa podem bloquear métodos de login. Verificar a identidade ativa antes de consultar ou criar, sem registrar credenciais, tokens ou identificadores pessoais nos artefatos.

## Fontes para conferir mudanças

- [Plugin oficial Power Automate](https://github.com/microsoft/power-platform-skills/blob/main/plugins/power-automate/README.md)
- [Ações de fluxos de área de trabalho](https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference) — referência distinta de Cloud Flow.

## Premissas e risco

O fluxo com Teams foi uma prova de autoria com destino placeholder, não uma automação pronta para produção. A assinatura do conector, as políticas do tenant e a disponibilidade das conexões podem mudar; sempre inspecionar a operação instalada e testar no ambiente de destino.
