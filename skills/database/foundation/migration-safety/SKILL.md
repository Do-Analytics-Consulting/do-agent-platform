---
name: migration-safety
description: Aplica Migration Safety na Do Analytics. Use quando a demanda envolver migration safety, sua revisão ou evidências.
---

# Migration Safety

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Migration Safety.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Separar expansão, backfill e contração.
7. Exigir prechecks, backup, rollback, integridade e evidência.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Migration Safety. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
