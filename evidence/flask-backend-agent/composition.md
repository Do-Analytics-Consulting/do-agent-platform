# Composição Flask e dependências transitivas

Data: 2026-11-05. T23–T25 concluídas; publicação/avaliação final pendentes.

## Contrato e registro

Agente Flask generalista specialist v0.2.0 planned,21 skills Flask e bases
compartilhadas explícitas. Mantidas ferramentas/MCP e proibição de segredos/PROD.
Handoffs para destinatários reais reconhecem frentes planned. Fixture sintética
de handoff validada contra schema; não representa confirmação de cliente real.
Catálogo:34 agentes,272 skills,11 MCPs; adaptador Flask existente preservado.
Treze casos concretos do agente; 105 das skills. São definições, não execuções
comportamentais. Textos operacionais consultam maturidade; não a fixam para sempre.

## Falha comprovada e correção

RED demonstrou: composição omitia transitivas de migration-safety; ausência de
transitiva não bloqueava compose; planned após composição não bloqueava resolve;
ciclo e dependência não-active em defaults também eram aceitos.
Foi acrescentado um único resolvedor de fecho com validação de registro, maturidade
e ciclos em readiness, defaults, compose e resolve. Validação antes da gravação,
sem mudança de policy/schema/MCP. Defaults continuam exigindo active.
O helper privado de materialização recebe seleção já validada, preservando
contrato e teste existente de rollback tardio.

Compatibilidade: resolve valida transitivas sem escrever nem ampliar a seleção
configurada de projetos antigos. Para materializar o novo fecho, recompor o projeto
explicitamente pelo runtime atualizado; não sobrescrever configuração divergente.
A correção será distribuída com build do plugin 0.3.0+codex.20261105000100;
merge do repositório não atualiza automaticamente instalação já existente.

## Verificação real

- RED pré-registro:6 erros+2 falhas esperados; handoff sintético aprovado.
- RED de transitivas/ciclos/defaults:6 falhas demonstraram a lacuna.
- GREEN focal:10 cenários Flask+2 inventário aprovados.
- Regressão existente:18 passaram; 2 incompatibilidades corrigidas na implementação,
  sem afrouxar asserções antigas. Reexecução afetada:12 passed em 55,37s.
- Candidata coerente final:10 passed em 49,60s; catálogo e22 manifestos promovidos
  somente no snapshot de teste e restaurados após os casos.
- G1:34/272/11 válidos; 1628 definições em 306 componentes; links válidos.
- Ruff dos 3 arquivos alterados e mypy do runtime: aprovados. Diff check: aprovado.

Comandos portáveis, usando Python com dependências do projeto:

```text
python -m pytest tests/test_do_agent_runtime.py -k flask
python -m pytest tests/test_platform.py -k "inventory_counts_and_statuses or report_is_consistent"
python scripts/validate_all.py
python scripts/run_evaluations.py
python scripts/check_links.py
ruff check plugins/do-agent/runtime/do_agent.py tests/test_do_agent_runtime.py tests/test_platform.py
mypy plugins/do-agent/runtime/do_agent.py
```

A seleção exata dos testes de inventário e regressão foi registrada na execução.
Resultados acima precedem o exemplo integrado; não são suíte integral, ensaio
Docker ou avaliação comportamental. Nenhum status real foi promovido.
