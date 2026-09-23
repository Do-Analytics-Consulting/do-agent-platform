---
name: partitioning-strategy
description: Aplica Partitioning Strategy na Do Analytics. Use quando a demanda envolver partitioning strategy, sua revisão ou evidências.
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

## Entrada

Volume, crescimento, retenção, padrões de acesso, chave candidata, janela operacional e métricas de base.

## Saída

Análise de viabilidade, hipótese de poda, riscos operacionais, plano de reversão e aceite.

## Limites

Não assumir que engines particionam, podam ou movem dados do mesmo modo. Não acessar banco, credenciais ou PROD.
