---
name: design-flow-desktop
description: Coordena autoria Robin e subfluxos Power Automate Desktop, com gravação via MCP em fluxo existente autorizado ou colagem no PAD. Compõe skills próprias para web/UI e conectores.
---

# Design Flow Desktop

## Procedimento

1. Confirmar objetivo, cliente, ambiente, aplicativo, entradas, saídas e aceite. Identificar contas, caminhos, credenciais e elementos de interface locais sem registrar valores reais ou segredos.
2. Dividir o fluxo nos subfluxos necessários, definindo chamadas, entradas, saídas e escopo das variáveis. Para cada um, entregar um `.md` com dependências, preparação, placeholders, teste e **um bloco `text` Robin completo** para fluxo tradicional. Em fluxo existente e ambiente autorizado, descobrir `flowId` e a origem `dataverseUrl` pelo [procedimento de descoberta](references/guia-operacional-desktop.md#descoberta-do-endpoint-dataverse) antes de pedir a URL ao usuário; passar ambos por chamada ao MCP local. Ele verifica `category`, estado gerenciado, ETag e tipo de organização Dataverse (`Default`, Sandbox ou Developer) antes de gravar. Registrar a abertura no designer e a execução separadamente. Sem esse acesso, o usuário copia **somente o conteúdo do bloco** para a área de ações do subfluxo correspondente no PAD; não importa o `.md`. Conferir sintaxe e versão do PAD conforme [guia operacional](references/guia-operacional-desktop.md).
3. Usar os [catálogos de ações e conectores](references/catalogs/pad-actions/INDEX.md) para descobrir possibilidades, mas gerar Robin apenas com sintaxe observada em exportação do PAD e validada conforme o [guia operacional](references/guia-operacional-desktop.md). Para ações web/UI, compor `automate-ui-desktop`; para `External.InvokeCloudConnector`, compor `use-connectors-desktop`. Registrar separadamente o que foi aberto no designer e o que foi executado.
4. Marcar cada seletor, caminho, aplicativo, conta e elemento dependente da máquina como placeholder. Solicitar ajuste humano no PAD quando o caso exigir captura de seletor, conexão, credencial ou parâmetro que ainda não foi validado; não transformar esse ajuste em etapa obrigatória para toda ação. Testar e retestar cada seletor no aplicativo aberto, corrigir ações não reconhecidas e conferir entradas, saídas, credenciais e tratamento de erro antes de salvar.
5. Registrar em campos separados: colagem aceita pelo PAD (ações e elementos criados), correções e teste no designer (seletores, caminhos, versões e erros), e execução real no modo e máquina previstos (resultado e efeito observado). Colagem aceita não demonstra execução. A referência [exemplo-robin-sanitizado.md](references/exemplo-robin-sanitizado.md) registra a conferência já realizada pelo responsável e serve de modelo mínimo.
6. Entregar artefato, teste, documentação, evidências, riscos e premissas. Pedir ajuste ou validação humana para UI, aplicativo, credencial e conta local quando necessário; encaminhar integrações Cloud e itens fora do domínio por handoff.

## Limites

Não executar em PROD, publicar, expor credenciais nem afirmar que o FlowAgent MCP cria ações Desktop. Um seletor placeholder ou ação não reconhecida precisa de correção no designer; não declarar o fluxo funcional só pela colagem.
