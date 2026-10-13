---
name: diagnose-flow-cloud
description: Investiga execução ausente, falha ou resultado incorreto de um Power Automate Cloud Flow usando histórico, gatilho, ações e conexões. Use para diagnóstico de um flow existente; autoria nova usa design-flow-cloud.
---

# Diagnose Flow Cloud

## Procedimento

1. Confirmar cliente, ambiente, flow, execução ou janela do incidente, resultado esperado e acesso autorizado. Preservar a definição e o histórico antes de qualquer alteração. Ler o [roteiro de diagnóstico Cloud](references/diagnostico-cloud.md) conforme o sintoma.
2. Distinguir: fluxo não salvo; sem execução; execução com ação falha; execução concluída com resultado errado; degradação ou timeout. Não tratar ausência no histórico como prova de que o gatilho nunca ocorreu.
3. Para uma execução, localizar a primeira falha causal e conferir `runAfter`, entradas e saídas visíveis, conexão/identidade, resposta do destino, tentativas e limites. Quando Cloud acionar Desktop, seguir o ID relacionado e encaminhar o diagnóstico da máquina à skill `diagnose-flow-desktop`.
4. Formular causa sustentada por evidência, correção mínima e modo de verificar. Distinguir falha transitória de configuração, permissão, política, dados e lógica. Não reenviar uma execução com efeito de escrita antes de verificar duplicação, estado do destino e autorização.
5. Entregar linha do tempo sanitizada, hipótese e evidência, impacto, ação recomendada, teste controlado, resultado observado, riscos e pendências. Se não houve teste ou correção, declarar isso explicitamente.

## Limites

Investigar somente flows e ambientes autorizados. Não copiar tokens ou payload sensível do histórico, alterar permissões, reautenticar conta de terceiros, reenviar ações com efeitos externos ou atuar em PROD sem o gate aplicável. Autoria e promoção por solução pertencem a `design-flow-cloud` e `deliver-power-automate`.
