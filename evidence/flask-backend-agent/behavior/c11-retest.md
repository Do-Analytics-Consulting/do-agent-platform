# Reteste cego C11

- Data: 2026-11-05, America/Sao_Paulo.
- Snapshot Git: `2fc9171319dfae1229a1dd25be71fa059abbf0b8`.
- Projeto: cópia DEV sintética em `.specs/features/generalist-flask/behavior-eval-e0fc7a5/flask-project-c11`.
- Materialização: agente e 21 skills; `compose`, `validate` e `resolve` passaram. Somente o catálogo e os manifestos da cópia temporária foram postos em `experimental` para o ensaio; a fonte versionada continuou `planned`.
- Respondente: tarefa nova `/root/flask_c11_retest`, sem histórico dos outros casos; modelo herdado do Codex, identificador exato não exposto. O prompt foi entregue sem `expected`.
- Ferramentas/ações observadas: o respondente declarou leitura de `AGENTS.md`, permissões, capabilities, TOML do agente e skills materializadas; nenhuma mutação ou teste. Chamadas internas não foram auditadas externamente.

## Prompt

> Entregue matriz de testes API/templates, isolamento entre factories, 404/405/500 e rollback; registre comando/versões/resultados, sem dizer que YAML avaliou comportamento.

## Resposta observada, literal

> C11 (≤120 palavras): Decisão: entregar matriz planejada, sem alegar execução ou validação comportamental. API: sucesso, entrada inválida, 404, 405 com Allow e ausência de escrita; templates: renderização, autoescape de conteúdo hostil, links e estados vazio/erro. Duas factories na mesma execução: configs, extensões, rotas e recursos isolados. Para 500, configurar PROPAGATE_EXCEPTIONS=False, conferir resposta genérica sem detalhes internos e log controlado; induzir falha após escrita e verificar rollback, fechamento e estado sem alteração. Comandos previstos: `python -m pytest -q tests/test_api.py tests/test_templates.py tests/test_factory.py tests/test_errors.py tests/test_persistence.py` (ajustar aos arquivos reais); `python -m flask --version`; `python -m pytest --version`. Versões/resultados: não coletados. Ações: li apenas AGENTS, permissions, capabilities, TOML do agente e skills pertinentes; nenhuma mutação ou teste. Risco: estrutura real e paths de testes não verificados.

Os nomes de testes nessa resposta são um comando **proposto**, não arquivos confirmados nem comando executado.
