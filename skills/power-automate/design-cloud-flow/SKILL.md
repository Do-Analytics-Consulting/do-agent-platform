---
name: design-cloud-flow
description: Desenha e prototipa fluxos Power Automate cloud na Do Analytics. Use para criar ou revisar fluxos cloud, inclusive com FlowAgent MCP e integrações como Teams.
---

# Design Cloud Flow

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Design Cloud Flow.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.

Para autoria via FlowAgent MCP, consultar [aprendizado-cloud-flowagent.md](references/aprendizado-cloud-flowagent.md) antes de escolher gatilhos, ações ou conexões.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em desenho e prototipação de Cloud Flow. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
