---
name: do-project-delivery
description: Divide uma demanda Do em entregas verificáveis, responsáveis e handoffs. Use para planejar ou acompanhar trabalho entre especialistas até a PR e o aceite.
---

# Do Project Delivery

## Procedimento

1. Confirme cliente, ambiente, objetivo, prazo, critérios de aceite e capacidades efetivamente ativas. Não atribua trabalho a agente `planned`.
2. Divida por domínio e ownership. Para cada pacote, registre responsável, entrada, artefato, dependências, teste e condição de conclusão.
3. Ordene os pacotes pela dependência e pelo risco. Paralelize apenas quando paths e decisões não se chocarem; use handoff explícito para mudança de domínio.
4. Acompanhe evidência de implementação, CI, revisão e UAT separadamente. Trate bloqueio como decisão: corrigir, reduzir escopo com aceite ou encaminhar ao responsável.
5. Consolide a PR com comportamento final, riscos, premissas, pendências e rollback. A aprovação humana encerra o fluxo de integração e qualquer passagem a PROD.

## Saída

Entregue plano curto por pacote, estado real e próximo responsável. Não declare concluído um pacote apenas porque artefato ou caso de avaliação existe; confirme o resultado observável.

Exemplo: se `qa-automation-agent` está `planned`, atribua a revisão da PR a uma pessoa disponível. Registre o handoff de QA sem apresentar o agente como materializado.
