---
name: indexing-strategy
description: Decide se um índice melhora um padrão de acesso medido sem impor custo excessivo de escrita.
---

# Indexing Strategy

## Decisão

Priorizar uma hipótese mensurável de acesso antes de propor índice; seletividade, frequência, latência, escrita e lock importam mais que um padrão fixo.

## Procedimento

1. Registrar consulta, predicados, joins, frequência, volume e métrica de base.
2. Formular hipótese de melhoria e estimar custo de escrita, armazenamento e lock.
3. Comparar alternativas por seletividade e ordem de acesso, incluindo não criar índice; medir o plano na engine escolhida antes de alterar o físico.
4. Definir critério de parada, plano de reversão e monitoramento posterior.
5. Encaminhar sintaxe, índices concorrentes/online, parciais e covering à skill da tecnologia selecionada.

## Exemplo de decisão

Na busca de pedidos por `cliente_id` e intervalo de `criado_em`, formular um índice candidato somente após medir p95, leituras e frequência da consulta. Comparar o plano sem e com o candidato em dados representativos; medir também inserções e atualizações de pedidos. Se o filtro retorna grande parte da tabela, a engine prefere varredura ou a escrita piora além do limite aceito, rejeitar o índice e registrar a evidência. A ordem física, o método e a operação online dependem da engine.

## Entrada

Consulta ou padrão de acesso, métricas de base, volume, frequência de escrita, janela e risco de lock.

## Saída

Hipótese, métricas antes/depois, trade-offs de escrita, reversão, riscos e critérios de aceite.

## Limites

Não prescrever DDL, método de criação ou comportamento de lock sem engine. Não acessar banco, credenciais ou PROD.

## Referências

- [PostgreSQL Examining Index Usage](https://www.postgresql.org/docs/current/indexes-examine.html) e [SQL Server Index Design Guide](https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-index-design-guide): uso real e custo de manutenção importam mais que criar índices por padrão.
