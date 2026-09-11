# Capabilities analíticas ativas — tarefas

**Design:** `.specs/features/active-analytics-capabilities/design.md`
**Status:** Done

## Plano

`T1 → T2 → T3 → T4 → T5`

### T1: Provar o defeito e os contratos

**Onde:** `tests/test_do_agent_runtime.py`, `tests/test_platform.py`
**Depende de:** nenhum
**Requisito:** CAP-01, CAP-02, CAP-05, CAP-07
**Teste/gate:** pytest focalizado.

### T2: Unificar e corrigir a materialização

**Onde:** `plugins/do-agent/runtime/do_agent.py`
**Depende de:** T1
**Requisito:** CAP-01, CAP-02, CAP-05, CAP-06
**Teste/gate:** pytest focalizado.

### T3: Registrar Python e alinhar defaults

**Onde:** agente Python, adapter, template, catálogo, ownership e scaffold.
**Depende de:** T2
**Requisito:** CAP-03, CAP-04
**Teste/gate:** validate_all + pytest focalizado.

### T4: Promover componentes comprovados

**Onde:** manifests e `catalog.yaml` de PBI, Fabric, Databricks, Python e spec-driven.
**Depende de:** T3
**Requisito:** CAP-03
**Teste/gate:** harness de avaliações + validadores.

### T5: Validar e documentar a entrega

**Onde:** docs geradas e evidências locais.
**Depende de:** T4
**Requisito:** CAP-07
**Teste/gate:** suíte completa, Ruff, mypy, links, segredos e `git diff --check`.

## Verificações de consistência

| Tarefa | Dependência no corpo | Diagrama | Status |
| --- | --- | --- | --- |
| T1 | nenhuma | início | OK |
| T2 | T1 | T1 → T2 | OK |
| T3 | T2 | T2 → T3 | OK |
| T4 | T3 | T3 → T4 | OK |
| T5 | T4 | T4 → T5 | OK |

Os testes ficam no mesmo passo das mudanças de runtime/catálogo; tarefas documentais usam os mesmos gates de integração. Nenhuma tarefa é paralela porque catálogo, template e runtime compartilham estado.

## Resultado

- T1–T5 concluídas.
- Bootstrap materializa as bases ativas, incluindo `do-spec-driven`.
- PBI, Fabric, Databricks e Python foram compostos em testes ponta a ponta.
- Suíte completa: 44 casos aprovados; validações, avaliações, links, segredos, lint e type-check aprovados.
- Sem commit, push ou deploy.
