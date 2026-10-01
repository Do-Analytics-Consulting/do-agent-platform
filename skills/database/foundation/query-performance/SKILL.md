---
name: query-performance
description: Diagnostica consultas lentas com baseline, plano observado e hipóteses testáveis antes de alterar índices.
---

# Query Performance

## Decisão

Investigar desempenho pela consulta, dados e plano observados; não atribuir lentidão a índice, schema ou engine sem uma medida de base.

## Procedimento

1. Registrar consulta, parâmetros representativos, volume, concorrência e SLO afetado.
2. Capturar distribuição de latência, linhas retornadas, leituras e plano de execução na tecnologia autorizada; distinguir estimativas de linhas reais.
3. Isolar hipótese de cardinalidade, estatísticas, acesso, join, agregação, transferência ou bloqueio; registrar o que refutaria cada hipótese.
4. Comparar uma alteração por vez em ambiente seguro e dados representativos; medir latência, recursos e efeitos sobre outras consultas e escritas.
5. Registrar critério de parada, rollback e handoff para ajuste físico específico de engine.

## Exemplo de diagnóstico

Uma busca de pedidos por cliente e período excede o SLO. Registrar parâmetros frequentes e raros, volume por cliente e latência p50/p95 antes de propor índice. Se o plano estima poucas linhas e lê muitas, verificar estatísticas e distribuição antes de concluir que falta índice; se o tempo vem de bloqueio, um índice pode não resolver. Aceitar a hipótese somente quando a comparação reduzir o tempo sob a carga relevante sem regressão acima do limite acordado.

## Entrada

Consulta, parâmetros, plano, métricas de base, volume, concorrência e SLO.

## Saída

Diagnóstico, hipótese, comparação medida, riscos, reversão e aceite.

## Limites

Não gerar comandos de plano nem alteração física sem engine e ambiente autorizados. Não acessar banco, credenciais ou PROD.

## Referências

- [PostgreSQL Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) e [SQL Server Index Design Guide](https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-index-design-guide): estimativas, planos e custo de escrita exigem medição no workload real.
