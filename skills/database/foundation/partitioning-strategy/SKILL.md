---
name: partitioning-strategy
description: Avalia particionamento por poda, retenção e custo operacional antes de propor mudança física.
---

# Partitioning Strategy

## Decisão

Particionar somente quando volume, ciclo de vida e poda de partição mensuráveis justificarem a complexidade operacional e de migração.

## Procedimento

1. Registrar volume, crescimento, retenção, consultas, chave candidata e frequência de poda.
2. Comparar particionamento com arquivamento, índice e manutenção sem partição.
3. Avaliar distribuição desigual, escrita, manutenção, limites de chave e dependências de unicidade.
4. Definir migração, validação, reversão e observabilidade antes de qualquer alteração física.
5. Encaminhar estratégia de chave, DDL, operações online e limites ao dialeto escolhido.

## Exemplo de decisão

Uma tabela de eventos cresce por mês e exige retenção de 24 meses. Comparar partições mensais com arquivamento e índices sobre a tabela atual. Se as consultas críticas não filtram pela data da partição, não atribuir ganho de leitura à poda; medir a proporção de partições acessadas. Verificar como unicidade, chaves e remoção de dados funcionam na engine escolhida antes de prometer retenção barata. Rejeitar a proposta se não houver ganho mensurável ou operação sustentável.

## Entrada

Volume, crescimento, retenção, padrões de acesso, chave candidata, janela operacional e métricas de base.

## Saída

Análise de viabilidade, hipótese de poda, riscos operacionais, plano de reversão e aceite.

## Limites

Não assumir que engines particionam, podam ou movem dados do mesmo modo. Não acessar banco, credenciais ou PROD.

## Referências

- [PostgreSQL Table Partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html): poda depende dos filtros; unicidade e manutenção impõem limites que devem ser validados na engine.
