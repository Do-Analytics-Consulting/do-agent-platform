---
name: databricks-pipelines
description: Aplica Databricks Pipelines (Lakeflow Spark Declarative Pipelines, streaming/batch, CDC) na Do Analytics. Use quando a demanda envolver pipeline declarativo, sua revisão ou evidências.
---

# Databricks Pipelines (Lakeflow Spark Declarative Pipelines)

**Primeiro**: usar `databricks-core` pra CLI, autenticação e perfil. SDP = LDP = Lakeflow Declarative Pipelines = (antigo) DLT — nomes intercambiáveis.

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Databricks Pipelines.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.

## Decidir tipo de dataset primeiro

- Fonte streaming/incremental → **Streaming Table** (Auto Loader pra arquivo, leitura streaming pra Kafka/Kinesis/Event Hubs, Auto CDC pra upsert/SCD1/SCD2).
- Fonte batch/histórica, agregação full-scan → **Materialized View**.
- Lógica intermediária não persistida → **Temporary View** (obrigatório como pré-processamento antes de Auto CDC).
- Múltiplas fontes pro mesmo destino → **Append Flows** (nunca `UNION` entre streams).
- Saída pra sistema externo (só Python) → **Sink**.
- Regra de qualidade de dado, em qualquer tipo → **Expectations**.

## Gotchas reais (evita erro comum)

- `CREATE OR REPLACE STREAMING TABLE`/`MATERIALIZED VIEW` não existe — é `CREATE OR REFRESH`.
- Agregação sobre fonte streaming precisa de Materialized View com leitura batch (`spark.read`/`SELECT` sem `STREAM`) — Streaming Table é append-only, não recomputa agregado quando a linha de origem muda.
- Não dá pra trocar tipo de dataset (ST↔MV) in place, nem com full refresh — precisa dropar e recriar.
- SCD2 usa `__START_AT`/`__END_AT` (duplo underscore) — linha atual é `WHERE __END_AT IS NULL`.
- Sink pra Kafka/Event Hubs exige coluna `value` serializada: `to_json(struct(*)) AS value`.
- Materialized View só recalcula incremental de verdade com serverless + `delta.enableRowTracking = true` na fonte — sem os dois, cai pra recompute completo.
- Pipeline `INITIALIZING` parado em serverless é normal (cold start de poucos minutos) — não matar.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Databricks Pipelines. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

[databricks/databricks-agent-skills — databricks-pipelines](https://github.com/databricks/databricks-agent-skills/tree/main/skills/databricks-pipelines), instalável via `databricks aitools install`.
