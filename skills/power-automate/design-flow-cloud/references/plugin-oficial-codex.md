# Plugin oficial Power Automate no Codex

Procedimento observado em 2026-10-09 com `power-automate@power-platform-skills` 3.2.1 no Windows. Conferir a versão e as instruções do [plugin oficial](https://github.com/microsoft/power-platform-skills/blob/main/plugins/power-automate/README.md) antes de repetir. O plugin fornece o FlowAgent MCP para fluxos cloud; o uso de Robin no PAD é uma frente separada.

## Preparar e conectar

1. Confirmar Node.js 18+ e Azure CLI com `node --version` e `az --version`.
2. Instalar pelo Codex CLI, se ainda não estiver instalado:

   ```powershell
   codex plugin marketplace add microsoft/power-platform-skills
   codex plugin add power-automate@power-platform-skills
   ```

3. Verificar a instalação com `codex plugin list | Select-String 'power-automate@power-platform-skills'`. Conferir se `codex mcp list` mostra `flowagent` habilitado. Se o plugin estiver instalado e o MCP ausente, localizar o `server/mcp.mjs` **dentro da versão instalada** e registrar uma única vez:

   ```powershell
   $mcpBundle = '<caminho absoluto da versão instalada>\server\mcp.mjs'
   codex mcp add flowagent -- node $mcpBundle
   ```

   Substituir o marcador pelo caminho real; não fixar na capability o diretório de uma máquina.

   Um registro `flowagent` pode permanecer após a desinstalação do plugin e apontar para um bundle inexistente. Nesse caso, conferir `codex plugin list` e a existência de `server/mcp.mjs` antes de considerar o MCP disponível. Se o marketplace já estiver configurado, `codex plugin add power-automate@power-platform-skills` reinstala o plugin; só refazer `marketplace add` quando ele estiver ausente.

4. Reiniciar a sessão do Codex após registrar o MCP e conferir se as ferramentas `mcp__flowagent__*` aparecem. O registro em `codex mcp list` sozinho não prova que as ferramentas estão disponíveis na conversa atual.
5. Autenticar com a conta autorizada e verificar a identidade antes de consultar ambientes. O procedimento de Azure CLI que funcionou no Windows está em [aprendizado-cloud-flowagent.md](aprendizado-cloud-flowagent.md#autenticação-que-funcionou-nesta-sessão). A parte de conexões usa sessão MSAL própria: se a conta efetiva divergir, inspecionar `list_accounts` e `whoami` do FlowAgent; `az login` não troca automaticamente essa identidade.
6. Executar `list_environments` como teste de acesso. Confirmar o ambiente selecionado antes de `list_flows`, conexões ou criação. Tratar falhas de permissão, organização desabilitada e identidade divergente como problemas distintos.

## Autoria assistida

- Usar as skills oficiais `create-flow` ou `build-flow` quando disponíveis, sob as regras locais de ambiente e aprovação. Inspecionar `get_connector` e `get_operation_details` para obter a assinatura da ação antes de escrever a definição; não copiar IDs de conexão entre ambientes.
- Para a integração testada com Teams, consultar [aprendizado-cloud-flowagent.md](aprendizado-cloud-flowagent.md): filtrar `list_connections` por `shared_teams`, validar, executar preflight, criar em `Stopped` e reler o resultado.
- Substituir placeholders e executar teste controlado com destino verificado antes de habilitar. `validate_flow`, `preflight_flow` e exibição no designer não demonstram entrega da mensagem.

## Evidência e limite desta integração

Na sessão inicial o plugin 3.2.1 e o servidor `flowagent` foram registrados no Codex. As ferramentas MCP não ficaram visíveis diretamente naquela conversa; os dois protótipos cloud foram criados usando o servidor empacotado por stdio e depois validados pelo usuário no designer. Em 2026-10-13, após desinstalação e reinstalação pelo CLI, o bundle respondeu ao handshake MCP e listou 62 ferramentas. Na sessão seguinte, `doctor` respondeu diretamente e passou nas nove verificações após selecionar o ambiente. Não registrar credenciais, tokens, IDs pessoais ou conexões reais neste repositório.
