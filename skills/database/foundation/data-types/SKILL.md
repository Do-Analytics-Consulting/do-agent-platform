---
name: data-types
description: Escolhe tipos lógicos por domínio, precisão e semântica temporal antes do mapeamento para uma engine.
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

## Exemplo de decisão

Para `pedido.valor_total`, registrar moeda e escala contratual e exigir representação exata; um tipo binário aproximado não preserva centavos. `pedido.pago_em` representa um instante, enquanto `pedido.data_faturamento` representa uma data civil: não tratar ambos como o mesmo conceito temporal. Antes de reduzir precisão ou converter dados legados, contar valores que seriam arredondados, truncados ou deslocados de data; se houver perda não aceita pelo dono do dado, bloquear a conversão.

## Entrada

Semântica do atributo, valores, precisão/escala, fuso, volume e retenção.

## Saída

Catálogo de dados, matriz tipo-domínio, conversões, riscos e critérios de aceite.

## Limites

Não inferir timezone, precisão ou tipo de PII; não acessar banco, segredos ou PROD.

## Referências

- [PostgreSQL Data Types](https://www.postgresql.org/docs/current/datatype.html) e [Date/Time Types](https://www.postgresql.org/docs/current/datatype-datetime.html): distinções entre números exatos, aproximados e valores temporais.
