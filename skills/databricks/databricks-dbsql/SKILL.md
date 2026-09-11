---
name: databricks-dbsql
description: Aplica Databricks SQL avançado (DBSQL, SQL warehouse, stored procedures, materialized views, pipe syntax, AI functions) na Do Analytics. Use quando a demanda envolver SQL avançado no Databricks.
---

# Databricks SQL (DBSQL)

**Primeiro**: usar `databricks-core` pra CLI, autenticação e perfil.

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de DBSQL.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.

## Quando usar

Invocar sempre que o pedido mencionar: SQL warehouse, SQL scripting (`BEGIN...END`, `DECLARE`, `IF/WHILE/FOR`), stored procedure (`CREATE PROCEDURE`, `CALL`), materialized view, recursive CTE (`WITH RECURSIVE`), transação multi-statement, tabela/view temporária, pipe syntax (`|>`), geoespacial (H3, `ST_`), collation, AI function (`ai_query`, `ai_classify`, `ai_extract`, `ai_gen`), `http_request`, `remote_query`, `read_files`, Lakehouse Federation.

## Gotchas

- SQL Scripting e Stored Procedures exigem DBR 16.3+/17.0+ — confirmar versão do warehouse/cluster antes de propor a sintaxe, não assumir disponibilidade.
- Materialized View é Pro/Serverless — não funciona em warehouse Classic sem esse tier.
- `WITH RECURSIVE` e transação `BEGIN ATOMIC...END` são recursos recentes/preview — validar suporte no ambiente do cliente antes de entregar como solução final.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em DBSQL. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

[databricks/databricks-agent-skills — databricks-dbsql](https://github.com/databricks/databricks-agent-skills/tree/main/skills/databricks-dbsql), instalável via `databricks aitools install`.
