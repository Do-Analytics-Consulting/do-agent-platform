---
name: design-flow-cloud
description: Desenha e prototipa fluxos Power Automate cloud na Do Analytics. Use para criar ou revisar fluxos cloud, inclusive com FlowAgent MCP e integrações como Teams.
---

# Design Flow Cloud

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Design Flow Cloud.
2. Quando usar o plugin oficial no Codex, seguir [plugin-oficial-codex.md](references/plugin-oficial-codex.md): conferir instalação, ferramenta FlowAgent efetiva na sessão, identidades Azure CLI e MSAL/conexões e ambiente escolhido antes de criar ou alterar.
3. Seguir a [pesquisa oficial e checklist Cloud](references/autoria-cloud-oficial.md) para decidir gatilho, conectores, dados, controle, falhas, ALM, testes e segurança. Confirmar no tenant as capacidades, políticas e limites que variam por licença e ambiente.
4. Para cada ação de conector, consultar `get_connector` e `get_operation_details` na versão instalada, conferir parâmetros obrigatórios, conexão autorizada e referências do ambiente. Validar ações HTTP e expressões separadamente. Usar [aprendizado-cloud-flowagent.md](references/aprendizado-cloud-flowagent.md) para os resultados já observados.
5. Adaptar, quando pertinente, o padrão sanitizado de [relatório periódico ou execução com polling](references/padroes-cloud-sanitizados.md). Definir entradas, saídas, `runAfter`, retry, timeout, resposta vazia e caminhos de erro antes de montar a definição; não transportar valores de outro cliente ou ambiente.
6. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD. Validar a definição, executar preflight quando disponível, salvar o protótipo em `Stopped` com destinos placeholder ainda não definidos e reler estado e definição salvos.
7. Registrar separadamente: definição e referências inspecionadas; resultado de `validate_flow`; preflight e conexões; inspeção humana no designer; execução controlada com histórico, saídas, destinatário e ajustes humanos. Uma etapa aprovada não comprova as seguintes.
8. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas. Bloquear destruição ou produção até aprovação humana. Encaminhar itens fora do escopo por handoff.

Para Power Automate Desktop, usar um procedimento específico de Robin/PAD; o FlowAgent MCP não foi validado para criar ações desktop nesta sessão.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em desenho e prototipação de Cloud Flow. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
