---
name: schema-evolution
description: Aplica Schema Evolution na Do Analytics. Use quando a demanda envolver schema evolution, sua revisão ou evidências.
---

# Schema Evolution

## Decisão

Evoluir schema por expand → backfill → validate → contract, preservando compatibilidade enquanto produtores e consumidores migram.

## Procedimento

1. Mapear consumidores, produtores, contrato atual e mudança pretendida.
2. Definir etapa de expansão compatível e prechecks de volume, nulidade, integridade e janela.
3. Planejar backfill idempotente, validação mensurável e critério de parada.
4. Contrair somente depois da evidência de adoção, com rollback documentado para cada etapa.
5. Encaminhar DDL, lock, transação e comportamento de versão à tecnologia escolhida.

## Entrada

Contrato atual, consumidores, produtores, volume, compatibilidade, janela e critérios de aceite.

## Saída

Plano expand-contract, prechecks, evidência de validação, rollback, riscos e aceite.

## Limites

Não produzir DDL ou executar backfill sem engine, ambiente e aprovação autorizados. Não acessar banco, credenciais ou PROD.
