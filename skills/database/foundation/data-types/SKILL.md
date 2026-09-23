---
name: data-types
description: Aplica Data Types na Do Analytics. Use quando a demanda envolver data types, sua revisão ou evidências.
---

# Data Types

## Decisão

Escolher tipo lógico pela semântica, domínio de valores, precisão, escala, fuso, nulidade e retenção.

## Procedimento

1. Registrar significado, valores válidos, precisão e política de conversão para cada atributo.
2. Preferir tipos exatos para valores financeiros e separar instante, data local e duração.
3. Avaliar nulidade como regra de negócio, não como ausência de decisão.
4. Planejar expansão, backfill, validação e rollback antes de reduzir domínio ou precisão.
5. Encaminhar tipos físicos, conversões e DDL à tecnologia selecionada.

## Entrada

Semântica do atributo, valores, precisão/escala, fuso, volume e retenção.

## Saída

Catálogo de dados, matriz tipo-domínio, conversões, riscos e critérios de aceite.

## Limites

Não inferir timezone, precisão ou tipo de PII; não acessar banco, segredos ou PROD.
