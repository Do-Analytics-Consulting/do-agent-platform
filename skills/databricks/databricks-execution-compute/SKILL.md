---
name: databricks-execution-compute
description: Aplica execução de código e gestão de compute no Databricks (Databricks Connect, serverless, clusters interativos, SQL warehouses) na Do Analytics. Use quando a demanda envolver rodar código ou gerenciar compute.
---

# Databricks Execution & Compute

**Primeiro**: usar `databricks-core` pra CLI, autenticação e perfil.

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de rodar código ou provisionar compute.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.

## Decidir modo de execução

Se o projeto já usa DABs (`databricks.yml` no root), seguir `databricks-dabs` primeiro — `databricks bundle run` cobre job/pipeline/recurso. Senão:

| Modo | Uso | Startup | Linguagens |
|---|---|---|---|
| Databricks Connect | Spark (ETL, geração de dado) | instantâneo | Python (PySpark) |
| Job serverless | Processamento pesado (ML) | ~25-50s cold start | Python, SQL |
| Cluster interativo | Estado entre chamadas, Scala/R | ~5min se parado | Python, Scala, SQL, R |

Preferir Databricks Connect pra workload Spark; servir/escalar via serverless quando precisar de mais poder de processamento; cluster interativo só quando precisar manter estado entre chamadas ou linguagem que Connect não cobre.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em execução de código e gestão de compute. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

[databricks/databricks-agent-skills — databricks-execution-compute](https://github.com/databricks/databricks-agent-skills/tree/main/skills/databricks-execution-compute), instalável via `databricks aitools install`.
