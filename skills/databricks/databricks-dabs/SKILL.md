---
name: databricks-dabs
description: Aplica Databricks Asset Bundles / Declarative Automation Bundles (DABs) na Do Analytics. Use quando a demanda envolver deploy multi-ambiente de jobs, pipelines, dashboards, alerts ou apps via bundle.
---

# Databricks Asset Bundles (DABs)

**Primeiro**: usar `databricks-core` pra CLI, autenticação e perfil. É o mecanismo oficial de CI/CD pra recursos Databricks — dashboards, jobs, pipelines, alerts, volumes, apps.

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de DABs.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD via `targets` do bundle.
3. Gerar artefato versionável (`databricks.yml` + recursos), testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.

## Uso

Criar, configurar, validar, deployar, rodar e gerenciar recursos Databricks via bundle. Estrutura: `databricks.yml` (config raiz, path resolution, variáveis, targets multi-ambiente), `resources/*.yml` (definição por tipo de recurso).

## Gotchas

- SQL Alert tem schema próprio, diferente dos demais tipos de recurso — não assumir estrutura igual a job/pipeline.
- Validar (`databricks bundle validate`) antes de deployar — pega erro de config sem tocar ambiente.
- Permissão de recurso em bundle é por-recurso (nível varia por tipo) — não confundir com grant de Unity Catalog, são camadas diferentes de controle de acesso.
- Multi-ambiente (`dev`/`prod` targets) precisa de `mode: development` vs `mode: production` explícito no target — sem isso, comportamento de deploy pode divergir do esperado (prefixo de recurso, permissões default).

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato (`databricks.yml` + recursos), testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em DABs. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

[databricks/databricks-agent-skills — databricks-dabs](https://github.com/databricks/databricks-agent-skills/tree/main/skills/databricks-dabs), instalável via `databricks aitools install`.
