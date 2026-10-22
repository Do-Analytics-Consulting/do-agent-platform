# Modelo de parecer

Preencha com fatos observados. Não declare comando executado quando apenas
planejado. Use arquivos novos por avaliação/revisão no output autorizado.

```markdown
# Parecer QA — <id>

Data: <ISO timestamp>
Cliente confirmado: <id e confirmação>
Ambiente: <local/dev/hml>
Repositório: <identificador>
Revisão: <commit; alterações locais e snapshot/diff sanitizado, se houver>
Parecer: <aprovado/reprovado/inconclusivo>
Parecer anterior: <id/revisão ou nenhum>

## Escopo e permissões

Objetivo: <tarefa>
Entradas permitidas: <paths>
Outputs/temporários permitidos: <paths ou nenhum>
Capabilities/ferramentas resolvidas: <ids e limites>
Exclusões confirmadas: <critério, justificativa, confirmação ou nenhuma>
Cobertura por frente: <comprovada/planejada/não comprovada e evidência>

## Matriz de aceite

| Critério | Obrigatório | Método | Check/comando/procedimento | Esperado | Observado | Evidência/revisão | Resultado |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <id> | <sim/não> | <estático/execução/humano> | <check> | <valor/comportamento> | <observação> | <path/run> | <atendido/não atendido/não verificado/não aplicável> |

## Testes e CI

<Comandos realmente executados, ambiente, resultado, workflow/run/job/commit e
limite. Listar separadamente testes planejados/não executados e motivos.>

## Achados

<ID, critério, severidade/impacto, esperado, observado, passos e dados sintéticos
de reprodução, evidência sanitizada, destinatário da correção.>

## Conclusão e encaminhamento

<Critérios que determinam o único parecer do escopo de QA, lacunas e condições
pendentes, handoffs e aceite humano declarado obrigatório nesse escopo. Nova
revisão deve citar achados reavaliados e regressões pertinentes; preservar
parecer anterior.>

Gate de aprovação humana da entrega: <pendente/registrado e evidência; separado
dos critérios de aceite QA, não concede merge/deploy/aceite de negócio>

Riscos: <residuais>
Premissas: <não transformar em fatos>
```

`Não aplicável` exige exclusão confirmada; não significa falta de ferramenta.
Falha comprovada no aceite determina reprovado, inclusive com lacunas. Sem
falha, lacuna obrigatória determina inconclusivo. Aprovado exige todos os
obrigatórios comprovados e nenhuma falha do aceite. Sem critérios não aprovar.

`human_approval_required: true` e `human-review` do manifesto preservam revisão e
aprovação humana da entrega. Não adicionam um critério ao escopo de QA nem
justificam um segundo parecer global inconclusivo. Por exemplo: C01/C02
estáticos comprovados, sem critério humano declarado obrigatório, resultam em
um parecer aprovado de QA; o gate humano da entrega fica separado e pendente.
Se HUM-01 fizer parte obrigatória do escopo, sua ausência torna inconclusivo,
salvo falha comprovada que já determine reprovação.

## Severidade

| Nível | Impacto observado |
| --- | --- |
| Crítica | Exposição de segredo/dado, corrupção/perda relevante ou isolamento violado; interromper teste afetado e encaminhar à segurança. |
| Alta | Fluxo principal ou controle de acesso falha, sem alternativa aceitável. |
| Média | Critério falha parcialmente, com impacto limitado ou alternativa viável. |
| Baixa | Violação localizada de baixo impacto. |

Recomendação fora do aceite é observação, não defeito. A severidade justifica
prioridade de correção; não muda o resultado de um critério falho.
