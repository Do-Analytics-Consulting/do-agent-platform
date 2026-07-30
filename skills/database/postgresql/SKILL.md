---
name: postgresql
description: Aplica Postgresql na Do Analytics. Use quando a demanda envolver postgresql, sua revisão ou evidências.
---

# Postgresql

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Postgresql.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Escolher PK estável e identity/bigint ou UUID conscientemente.
7. Avaliar B-tree, GIN, GiST, BRIN, parciais e INCLUDE com EXPLAIN.
8. Planejar locks, migração transacional e rollback PostgreSQL.
9. Não transportar regras de outras engines.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Postgresql. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
