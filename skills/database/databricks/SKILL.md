---
name: databricks
description: Aplica Databricks na Do Analytics. Use quando a demanda envolver databricks, sua revisão ou evidências.
---

# Databricks

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Databricks.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Usar Delta Lake, particionamento moderado, clustering/data skipping e Unity Catalog.
7. Tratar chaves/integridade como contratos testáveis.
8. Planejar evolução, MERGE idempotente e rollback.
9. Não usar índices relacionais em Delta.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Databricks. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
