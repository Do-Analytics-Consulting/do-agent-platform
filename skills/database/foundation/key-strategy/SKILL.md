---
name: key-strategy
description: Aplica Key Strategy na Do Analytics. Use quando a demanda envolver key strategy, sua revisão ou evidências.
---

# Key Strategy

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Key Strategy.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Decidir primary, natural, surrogate, composite, alternate, durable e hash keys pelo grão, estabilidade, distribuição e integração.
7. Documentar registros desconhecidos e unicidade.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Key Strategy. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
