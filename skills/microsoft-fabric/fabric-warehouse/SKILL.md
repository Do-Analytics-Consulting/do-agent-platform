---
name: fabric-warehouse
description: Projetar, criar, carregar, consultar e diagnosticar Microsoft Fabric Warehouse para serving analítico em T-SQL, incluindo modelagem dimensional, tipos, COPY/CTAS, transações, segurança, Query Insights, desempenho e limitações da plataforma. Não usar para OLTP, Spark/Delta authoring ou aplicar recursos de SQL Server sem verificar suporte Fabric.
---

# Fabric Warehouse

## Fluxo obrigatório

1. Confirmar cliente, ambiente, Warehouse, consumidor, grão, volume, frequência, SLA e aceite.
2. Inspecionar schemas, tabelas, views, dependências, permissões e padrão de consultas antes de alterar.
3. Modelar fatos/dimensões ou serving adequado; definir chaves, tipos, nulabilidade, retenção e contrato.
4. Selecionar ingestão e transformação com [references/warehouse-operations.md](references/warehouse-operations.md), verificando suporte vigente.
5. Implementar carga em lote reconciliável e evitar muitas mutações pequenas.
6. Validar unicidade e integridade na carga mesmo quando constraints forem apenas informativas ou tiverem suporte limitado.
7. Para performance, começar por Query Insights/baseline, plano, volume e concorrência; não recomendar recurso não suportado.
8. Após mudança, medir com workload comparável, reconciliar dados e registrar rollback.

## Regras

- Não transportar desenho OLTP normalizado sem avaliar consumo analítico.
- Não presumir índices, triggers, isolation level ou sintaxe de SQL Server/PostgreSQL.
- Selecionar colunas e limitar consultas exploratórias; evitar varredura irrestrita.
- Não aplicar clustering/CTAS sem medir filtros, cardinalidade e custo da troca.
- Toda query diagnóstica deve ser read-only, limitada e rastreável quando a capacidade permitir.

## Evidência mínima

DDL/definição, contrato, estratégia de carga, contagens e totais de controle, consultas de validação, baseline/desempenho, plano de troca, segurança e rollback.

## Entrada

Objetivo, contexto do cliente, ambiente, Warehouse e schemas autorizados, fontes, consumidores, modelo, volume, padrão de consulta, SLA/SLO e critérios de aceite.

## Saída

Modelo, SQL ou especificação de Warehouse versionável, testes de carga e consulta, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Encaminhar modelo semântico ao Power BI, ingestão visual a `fabric-copy-job`, orquestração a `fabric-pipelines` e acesso a `fabric-security`. Mudança destrutiva ou PROD exige aprovação.

## Fontes

- Microsoft Learn: [Query Insights](https://learn.microsoft.com/en-us/fabric/data-warehouse/query-insights)
- Microsoft Learn: [Warehouse performance guidelines](https://learn.microsoft.com/en-us/fabric/data-warehouse/guidelines-warehouse-performance)
- Microsoft Learn: [Ingest with pipelines](https://learn.microsoft.com/en-us/fabric/data-warehouse/ingest-data-pipelines)
