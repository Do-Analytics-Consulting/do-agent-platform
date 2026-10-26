# Power Automate Desktop Authoring MCP

Servidor MCP stdio para ler e editar `workflow.definition` (Robin) de um fluxo PAD existente no Dataverse. A capability Power Automate usa este servidor para Desktop e FlowAgent para Cloud. URL do Dataverse e GUID do fluxo são argumentos de cada chamada; o registro global não guarda destinos nem credenciais.

## Instalação em outra máquina

Requisitos: Windows, Node.js 20+ com npm, Azure CLI e acesso ao ambiente Dataverse. A partir da raiz deste repositório:

```powershell
$padServer = (Resolve-Path -LiteralPath 'mcp/servers/power-automate-desktop').Path
$node = (Get-Command node -ErrorAction Stop).Source
$nodeVersion = (& $node --version).TrimStart('v')
if ([version]::Parse($nodeVersion) -lt [version]'20.0') { throw 'Node.js 20+ é necessário' }
Get-Command npm, az, codex -ErrorAction Stop | Out-Null
Push-Location $padServer
npm ci
npm test
codex mcp add power-automate-desktop-authoring -- $node (Join-Path $padServer 'server.js')
Pop-Location
codex mcp get power-automate-desktop-authoring
```

Faça `az login` na conta e no tenant autorizados. Abra uma nova tarefa do Codex para carregar as ferramentas. Se o alias já existir, confira o registro com `codex mcp get` antes de substituí-lo. O código é versionado; `node_modules`, Node portátil, logs e evidências locais não são distribuídos.

Para atualizar uma instalação existente, atualize o checkout usado no registro, execute `npm ci` e `npm test` nessa pasta e reinicie o Codex para reiniciar o processo MCP. Confira o caminho com `codex mcp get power-automate-desktop-authoring`; se já aponta para esse checkout, o registro pode ser mantido. A correção de GUIDs usa o Zod já fixado no lockfile, sem nova dependência ou pacote a publicar.

## Ferramentas

1. `pad_read_flow(dataverseUrl, flowId)` retorna destino, metadados, ETag, hash SHA-256 e Robin.
2. `pad_preview_change(dataverseUrl, flowId, oldText, newText)` exige ocorrência exata e única e retorna hashes e ETag sem gravar.
3. `pad_apply_change(dataverseUrl, flowId, oldText, newText, expectedEtag)` relê, verifica ETag, altera com `If-Match` e confirma por releitura.
4. `pad_restore_change(changeId)` restaura a definição anterior somente se não houve edição concorrente.

`dataverseUrl` deve ser a origem HTTPS de um host Dataverse `*.api.crm*.dynamics.com`; `flowId` deve ser GUID. O servidor aceita apenas `category = 6` e fluxo não gerenciado. Não restringe gravações pelo tipo do ambiente; a conta do Azure CLI precisa ter permissão Dataverse para a operação. Cada gravação ainda exige ocorrência exata e única, ETag atual e releitura de confirmação.

Descubra essa origem na propriedade `ApiUrl` do [Global Discovery Service](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/discovery-service), conferindo o ambiente do fluxo. A URL do aplicativo (`https://example.crm2.dynamics.com`) não é aceita; a origem da Web API tem formato `https://example.api.crm2.dynamics.com`, sem `/api/data/v9.2/`. O [guia Desktop](../../../skills/power-automate/design-flow-desktop/references/guia-operacional-desktop.md#descoberta-do-endpoint-dataverse) traz o comando e o caminho alternativo pela API de ambientes. Um `provisioned: false` do FlowAgent não substitui a tentativa de descoberta e leitura pelo MCP.

Uma gravação confirmada pelo Dataverse não prova que o Robin abre no designer ou executa. Abra o fluxo no PAD e valide as ações e os efeitos separadamente. O MCP não cria, publica nem executa fluxos e não valida seletores locais. A referência de ações e conectores fica na [skill Desktop](../../../skills/power-automate/design-flow-desktop/references/catalogs/pad-actions/INDEX.md); ela ajuda a descobrir operações, mas não fornece Robin validado.

O backup usado por `pad_restore_change` vive apenas na memória do processo. Se o servidor encerrar após uma gravação, o `changeId` deixa de funcionar; preserve uma cópia externa antes de alterações importantes. O Robin pode conter dados sensíveis: não o registre em logs ou no Git.

Fontes: [esquema PAD v2](https://learn.microsoft.com/en-us/power-automate/desktop-flows/schema), [Dataverse workflow](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/webapi/reference/workflow?view=dataverse-latest), [tipos de organização](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/webapi/reference/organizationtype?view=dataverse-latest).
