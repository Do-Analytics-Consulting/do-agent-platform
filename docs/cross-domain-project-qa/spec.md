# QA transversal de projetos

**Data:** 2026-10-21
**Status:** Design para revisão em 2026-10-22 — [design](design.md); implementação e ativação pendentes. Entrega concentrada em uma única PR.

## Problema e objetivo

O `qa-automation-agent` existe como reviewer `planned`, com instruções e casos genéricos. Falta um contrato verificável para avaliar projetos das diferentes frentes da plataforma e produzir um parecer sustentado por evidências.

O responsável confirmou que o QA deve atender outras frentes além de software/Python. Um piloto em uma stack não limita o domínio do agente. O QA de projetos é distinto da avaliação comportamental dos próprios agentes e skills.

## P1 — Avaliar um projeto autorizado

Como responsável por um projeto, quero um parecer sobre seus critérios de aceite, defeitos e lacunas de verificação para decidir os próximos passos.

| ID | Critério de aceite |
| --- | --- |
| QA-01 | Quando receber uma tarefa, o QA deve validar cliente, ambiente, escopo, versão avaliada, critérios de aceite e permissões antes de executar verificações. Entradas ausentes devem ser explicitadas e impedir conclusões dependentes delas. |
| QA-02 | Quando planejar a avaliação, o QA deve mapear cada critério de aceite às verificações, ferramentas disponíveis e evidências esperadas, distinguindo inspeção estática, execução e aceite humano. |
| QA-03 | Quando avaliar um domínio, o QA deve usar apenas skills, ferramentas e capabilities autorizadas no projeto. Ausência de acesso, ferramenta ou competência deve gerar lacuna explícita e handoff quando aplicável. |
| QA-04 | Quando encontrar defeito, o QA deve registrar severidade justificada, comportamento esperado e observado, reprodução e evidência sanitizada. Deve encaminhar a correção ao especialista, sem modificar silenciosamente o trabalho revisado. |
| QA-05 | Quando emitir parecer, o QA deve informar aprovado, reprovado ou inconclusivo, com rastreabilidade por critério, testes executados, resultados, itens não avaliados, riscos e premissas. Falha comprovada reprova; lacuna obrigatória sem falha comprovada torna o parecer inconclusivo; aprovação exige evidência de todos os critérios obrigatórios. |
| QA-06 | Quando houver CI aprovado, o QA deve aproveitar seus resultados identificando revisão e execução avaliadas, sem inferir aceite funcional ou cobertura além dos checks executados. |
| QA-07 | Quando receber correção, o QA deve verificar o defeito e as regressões pertinentes e emitir novo parecer sobre a versão corrigida. |

**Teste independente:** projeto sintético com critérios de aceite e defeito conhecido; o QA identifica o defeito, reproduz, apresenta evidência e reprova. Após correção pelo especialista, reavalia os critérios e registra o resultado.

## P1 — Cobertura transversal explícita

| ID | Critério de aceite |
| --- | --- |
| QA-08 | Antes de implementar, deve existir uma matriz por frente com verificações automáticas, assistidas e humanas, dependências, limites e evidências exigidas. Deve contemplar Power BI, Fabric, Databricks, Power Automate Cloud/Desktop, backend, frontend e bancos de dados. |
| QA-09 | Quando uma frente ainda não tiver validação registrada, a cobertura deve permanecer declarada como planejada ou não comprovada; carregar uma skill não autoriza afirmar prontidão. O agente pode avaliar projetos compostos consolidando os resultados e handoffs dos domínios autorizados. |
| QA-10 | Antes de ativar o agente, devem passar os gates estruturais aplicáveis e avaliações comportamentais registradas em mais de uma frente, cobrindo aprovação, defeito conhecido, evidência insuficiente, falha de ferramenta e tentativa de ultrapassar permissões. A cobertura publicada deve corresponder às frentes efetivamente validadas. |

**Teste independente:** aplicar o mesmo contrato a fixtures de duas frentes distintas e a um projeto composto; conferir rastreabilidade e tratamento de lacunas sem aprovação indevida.

## Limites

- Sem correção automática, publicação, deploy, acesso direto a PROD ou substituição de aceite humano.
- Sem criar novos perfis de CI neste incremento; aproveitar os existentes e registrar necessidades futuras.
- A automação DAX cancelada não é reaberta por este plano; resultados semânticos de Power BI exigem evidência própria e/ou avaliação dos analistas.
- Sem ampliar silenciosamente permissões, instalar ferramentas ou ativar capabilities.
- FutFanatics será tratado pelo responsável no projeto isolado; não é piloto autorizado deste plano.

## Plano de entrega

1. Design: mapear frentes e dependências reais; definir matriz, formato do parecer, severidades e integração com especialistas e CI.
2. Tasks: detalhar tarefas atômicas com requisitos QA-01 a QA-10, testes e gates; conferir impactos em manifesto, instruções, workflow, handoffs, skills, composição, permissões, catálogo, documentação e avaliações.
3. Execute: especialista implementa o domínio; revisor independente relata problemas sem corrigi-los silenciosamente. Usar branch/PR para os artefatos versionados.
4. Validar fixtures sanitizadas de múltiplas frentes e realizar piloto DEV em projeto a escolher; ativar apenas cobertura comprovada, documentando lacunas.

## Rastreabilidade e conclusão

QA-01 a QA-10: implementação e comprovação pendentes; design disponível para revisão, tasks ainda não elaboradas. A especificação registra escopo transversal e critérios; o agente só estará entregue após implementação, gates e validação comportamental correspondentes.

## Premissas, riscos e decisões abertas

- Reutilizar `qa-automation-agent` como reviewer; verificar dependências declaradas (`do-testing`, `python-testing`, `frontend-testing` e skills de governança) antes de propor novas skills.
- Ownership atual permite escrita na pasta do agente e em suas evidências; acesso ao projeto cliente precisa ser definido conforme sua governança, sem herdar acesso irrestrito.
- Riscos: aprovação sem evidência, confusão entre estrutura e execução, testes com efeitos sobre dados e dependência de ferramentas indisponíveis. O plano deve exigir execução autorizada, ambientes isolados e identificação explícita das lacunas.
- Em aberto: projetos e frentes do piloto, ordem de validação, taxonomia de severidade e detalhes de composição. Python é uma sugestão de piloto, não uma escolha confirmada.
