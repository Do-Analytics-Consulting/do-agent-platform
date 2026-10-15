---
name: automate-ui-desktop
description: Desenha ações web e de interface desktop no Power Automate Desktop, mantendo seletores e repositórios de elementos como placeholders para ajuste na máquina do usuário.
---

# Automate UI Desktop

Use com `design-flow-desktop` quando o fluxo interagir com navegador ou interface Windows.

## Procedimento

1. Identificar aplicativo, versão, janela/página, tipo de elemento e modo de execução. Distinguir ação de automação web de ação de UI desktop; não trocar seus tipos de elemento.
2. Consultar o [catálogo de ações PAD](../design-flow-desktop/references/catalogs/pad-actions/INDEX.md) e obter a sintaxe Robin de um fluxo existente autorizado ou de exportação do PAD. Registrar versão e estado da evidência: exportada, reaberta após gravação e executada.
3. Manter seletor, hierarquia de elemento e repositório de UI/imagem específicos como placeholders. Não reutilizar capturas de outro usuário como se fossem portáveis. Se a ação precisar de um elemento ainda não capturado, indicar exatamente qual elemento o usuário deve capturar ou ajustar no PAD.
4. Entregar a ação/subfluxo Robin com pré-requisitos e pontos de ajuste. O `design-flow-desktop` coordena prévia e gravação pelo MCP quando o fluxo existente for autorizado.
5. No PAD do usuário, testar o seletor com o aplicativo aberto, conferir a ação no designer e executar em ambiente autorizado. Registrar os três resultados separadamente; uma gravação aceita pelo Dataverse não comprova seletor funcional.

## Limites

Sem captura local, a ação UI pode ter sintaxe documentada, mas sua execução fica pendente. Não inserir credenciais, dados de cliente ou seletores reais na skill. Não executar em PROD.
