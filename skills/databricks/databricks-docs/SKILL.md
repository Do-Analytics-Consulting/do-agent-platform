---
name: databricks-docs
description: Aplica consulta à documentação oficial Databricks (índice llms.txt) na Do Analytics. Use quando outra skill Databricks não cobrir o tópico ou for necessária referência autoritativa de API/configuração.
---

# Databricks Documentation Reference

Skill de referência, não de ação — não substitui `databricks-core`/skill de produto pra executar algo, só informa a decisão.

## Procedimento

1. Confirmar qual tópico não está coberto pelas skills específicas (`databricks-core`, `databricks-jobs`, `databricks-pipelines`, `databricks-unity-catalog`, `databricks-dbsql`, `databricks-dabs`, `databricks-execution-compute`, `databricks-python-sdk`).
2. Buscar `https://docs.databricks.com/llms.txt` (índice completo, organizado por categoria: Overview, Data Engineering, SQL & Analytics, AI/ML, Governança, Developer Tools).
3. Localizar seção relevante, buscar página específica.
4. Aplicar o aprendido via CLI/SDK real — esta skill só informa, quem executa é a skill de produto correspondente.
5. Registrar fonte consultada em evidência quando a decisão técnica depender dela.

## Entrada

Tópico não coberto por outra skill, ou necessidade de referência autoritativa.

## Saída

Trecho de documentação relevante + aplicação prática via skill de produto correspondente, evidência da fonte consultada.

## Limites

Só consulta e referência — não substitui a skill de produto pra executar a ação. Não acessar PROD, expor segredos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

[databricks/databricks-agent-skills — databricks-docs](https://github.com/databricks/databricks-agent-skills/tree/main/skills/databricks-docs), instalável via `databricks aitools install`. Índice: [docs.databricks.com/llms.txt](https://docs.databricks.com/llms.txt).
