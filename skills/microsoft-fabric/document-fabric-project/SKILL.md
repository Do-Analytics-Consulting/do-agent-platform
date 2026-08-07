---
name: document-fabric-project
description: Aplica Document Fabric Project na Do Analytics. Use quando a demanda envolver document fabric project, sua revisão ou evidências.
---

# Document Fabric Project

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Document Fabric Project.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.

## Documentação obrigatória

- Descrever objetivo, owner, ambiente, arquitetura, fontes, destinos, produtos de dado, grão, SLA, retenção e classificação de cada item crítico.
- Registrar linhagem e dependências entre pipeline, Dataflow, notebook, Lakehouse/Warehouse e semantic model, incluindo o que não é promovido automaticamente.
- Manter runbook para falha, reprocessamento, rollback, acesso e incidente, com evidência de última revisão.
- Separar fatos observados, premissas e decisões; não documentar segredo ou dado de cliente fora de seu repositório isolado.

## Fontes

Microsoft Learn — [Data lifecycle in Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/data-lifecycle), [Fabric security documentation](https://learn.microsoft.com/en-us/fabric/security/).

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Document Fabric Project. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
