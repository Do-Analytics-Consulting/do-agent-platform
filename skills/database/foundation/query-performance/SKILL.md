---
name: query-performance
description: Aplica Query Performance na Do Analytics. Use quando a demanda envolver query performance, sua revisão ou evidências.
---

# Query Performance

## Decisão

Investigar desempenho pela consulta, dados e plano observados; não atribuir lentidão a índice, schema ou engine sem uma medida de base.

## Procedimento

1. Registrar consulta, parâmetros representativos, volume, concorrência e SLO afetado.
2. Capturar métricas de base e plano de execução na tecnologia autorizada.
3. Isolar hipótese de cardinalidade, acesso, join, agregação, transferência ou bloqueio.
4. Comparar a alternativa em ambiente seguro e medir latência, recursos e regressão de escrita.
5. Registrar critério de parada, rollback e handoff para ajuste físico específico de engine.

## Entrada

Consulta, parâmetros, plano, métricas de base, volume, concorrência e SLO.

## Saída

Diagnóstico, hipótese, comparação medida, riscos, reversão e aceite.

## Limites

Não gerar comandos de plano nem alteração física sem engine e ambiente autorizados. Não acessar banco, credenciais ou PROD.
