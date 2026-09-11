---
name: databricks-jobs
description: Aplica Databricks Jobs (Lakeflow Jobs) na Do Analytics. Use quando a demanda envolver desenvolvimento e deploy de jobs via DABs, SDK ou CLI, sua revisão ou evidências.
---

# Databricks Jobs (Lakeflow Jobs)

**Primeiro**: usar `databricks-core` pra CLI, autenticação e perfil.

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Databricks Jobs.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.

## Scaffold de projeto

`databricks bundle init` scaffold não-interativo:
```
databricks bundle init default-python --config-file <(echo '{"project_name": "meu_job", "include_job": "yes", "include_pipeline": "no", "include_python": "yes", "serverless": "yes"}') --profile <PERFIL> < /dev/null
```
`project_name`: só letras, números e underscore. Depois de scaffoldar, criar `CLAUDE.md`/`AGENTS.md` no projeto apontando pra `databricks-core` (CLI/auth) e `databricks-jobs` (job específico).

## Tipos de task e triggers

Job orquestra DAG multi-task (notebook, Python, SQL, dbt, pipeline, JAR, `run_job`, `for_each`) com trigger cron, periódico, chegada de arquivo, atualização de tabela ou contínuo. Configurar via DABs (`resources/*.job.yml`), Python SDK ou CLI — DABs é o caminho recomendado pra versionamento.

## Gotchas

- Notificações, health rules, retries, timeout e filas são configuráveis por task e por job — não assumir default sensato sem checar o requisito do cliente.
- `run_now`/`repair`/`cancel`/`wait` via `manage_job_runs` (MCP) ou `databricks bundle run` (CLI/DABs) — preferir DABs quando `databricks.yml` já existir no projeto.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Databricks Jobs. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

[databricks/databricks-agent-skills — databricks-jobs](https://github.com/databricks/databricks-agent-skills/tree/main/skills/databricks-jobs), instalável via `databricks aitools install`.
