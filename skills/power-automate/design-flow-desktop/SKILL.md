---
name: design-flow-desktop
description: Desenha fluxos Power Automate Desktop e entrega Markdown com blocos Robin para colagem no PAD. Use para tarefas Desktop, seletores locais e subfluxos Robin.
---

# Design Flow Desktop

## Procedimento

1. Confirmar objetivo, cliente, ambiente, aplicativo, entradas, saídas e aceite. Identificar contas, caminhos, credenciais e elementos de interface locais sem registrar valores reais ou segredos.
2. Dividir o fluxo nos subfluxos necessários, definindo chamadas, entradas, saídas e escopo das variáveis. Para cada um, entregar um `.md` com dependências, preparação, placeholders, teste e **um bloco `text` Robin completo** para fluxo tradicional. O usuário copia **somente o conteúdo do bloco** para a área de ações do subfluxo correspondente no designer do PAD; não importa o `.md`. Conferir sintaxe do fluxo e versão do PAD antes da colagem, conforme [guia operacional](references/guia-operacional-desktop.md).
3. Usar nomes de ações e sintaxe conferidos em referência local. Para elementos de interface, incluir no mesmo bloco as ações e o `[ControlRepository][PowerAutomateDesktop]` completo, extraído de uma captura desses elementos no PAD. Não inventar repositório funcional: se a captura não estiver disponível, entregar o roteiro de captura como pendência e marcar o bloco como não pronto para colagem com UI.
4. Marcar cada seletor, caminho, aplicativo, conta e elemento dependente da máquina como placeholder. Instruir o responsável a substituir ou capturar no PAD, distinguir elementos web de desktop, testar e retestar cada seletor no aplicativo aberto, corrigir ações não reconhecidas e conferir entradas, saídas, credenciais e tratamento de erro antes de salvar.
5. Registrar em campos separados: colagem aceita pelo PAD (ações e elementos criados), correções e teste no designer (seletores, caminhos, versões e erros), e execução real no modo e máquina previstos (resultado e efeito observado). Colagem aceita não demonstra execução. A referência [exemplo-robin-sanitizado.md](references/exemplo-robin-sanitizado.md) registra a conferência já realizada pelo responsável e serve de modelo mínimo.
6. Entregar artefato, teste, documentação, evidências, riscos e premissas. Pedir validação humana para UI, aplicativo, credencial e conta local; encaminhar integrações Cloud e itens fora do domínio por handoff.

## Limites

Não executar em PROD, publicar, expor credenciais nem afirmar que o FlowAgent MCP cria ações Desktop. Um seletor placeholder ou ação não reconhecida precisa de correção no designer; não declarar o fluxo funcional só pela colagem.
