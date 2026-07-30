---
name: indexing-strategy
description: Aplica Indexing Strategy na Do Analytics. Use quando a demanda envolver indexing strategy, sua revisão ou evidências.
---

# Indexing Strategy

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Indexing Strategy.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Basear índices em predicados, joins, seletividade e custo de escrita.
7. Avaliar compostos, covering/INCLUDE, filtrados/parciais por engine.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Indexing Strategy. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
