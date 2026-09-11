---
name: databricks-python-sdk
description: Aplica Databricks Python SDK, Databricks Connect e REST API na Do Analytics. Use quando a demanda envolver automação via SDK/API Databricks fora do escopo de job/pipeline/bundle.
---

# Databricks Python SDK / Connect / REST API

**Primeiro**: usar `databricks-core` pra CLI, autenticação e perfil.

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de automação via SDK/API.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.

## Setup

Ambiente virtual (`.venv` ou `uv`). Spark: `uv pip install databricks-connect`. SDK: `uv pip install databricks-sdk`. CLI ≥0.278.0. Perfil default `DEFAULT` em `~/.databrickscfg`, ou `DATABRICKS_HOST`/`DATABRICKS_TOKEN`.

## Databricks Connect (Spark local contra cluster remoto)

```python
from databricks.connect import DatabricksSession
spark = DatabricksSession.builder.profile("MEU_PERFIL").getOrCreate()
df = spark.sql("SELECT * FROM catalog.schema.tabela")
```

**Importante**: nunca setar `.master("local[*]")` — quebra Databricks Connect.

## REST API direta

Pra operação ainda não coberta pelo SDK ou complexa demais via SDK:
```python
from databricks.sdk import WorkspaceClient
w = WorkspaceClient()
```

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em automação via SDK/Connect/REST API. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

[databricks/databricks-agent-skills — databricks-python-sdk](https://github.com/databricks/databricks-agent-skills/tree/main/skills/databricks-python-sdk), instalável via `databricks aitools install`. [SDK docs](https://databricks-sdk-py.readthedocs.io/en/latest/).
