---
name: indexing-strategy
description: Aplica Indexing Strategy na Do Analytics. Use quando a demanda envolver indexing strategy, sua revisão ou evidências.
---

# Indexing Strategy

## Decisão

Priorizar uma hipótese mensurável de acesso antes de propor índice; seletividade, frequência, latência, escrita e lock importam mais que um padrão fixo.

## Procedimento

1. Registrar consulta, predicados, joins, frequência, volume e métrica de base.
2. Formular hipótese de melhoria e estimar custo de escrita, armazenamento e lock.
3. Comparar alternativas por seletividade e ordem de acesso; medir o plano na engine escolhida antes de alterar o físico.
4. Definir critério de parada, plano de reversão e monitoramento posterior.
5. Encaminhar sintaxe, índices concorrentes/online, parciais e covering à skill da tecnologia selecionada.

## Entrada

Consulta ou padrão de acesso, métricas de base, volume, frequência de escrita, janela e risco de lock.

## Saída

Hipótese, métricas antes/depois, trade-offs de escrita, reversão, riscos e critérios de aceite.

## Limites

Não prescrever DDL, método de criação ou comportamento de lock sem engine. Não acessar banco, credenciais ou PROD.
