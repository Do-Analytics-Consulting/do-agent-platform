# Validação da frente Flask

Data: 2026-11-05. Máquina do responsável (Windows 11), worktree
`codex/platform-maintainer/generalist-flask`, base `25ad8d505d360145eb0bc9cb7b61c1122274d115`.
Agente e 21 skills estão **active** propostos na PR #62, por autorização do responsável em 2026-11-06.
O status da plataforma não declara serviço de cliente pronto.

Só aparece aqui o que foi executado nesta sessão, com a saída obtida. O que não rodou está
listado em [Limites](#limites) como não comprovado.

## Ambiente de execução

- CPython 3.12.13 (gerenciado por uv, sem instalação global).
- Pacotes do exemplo isolados via `PYTHONPATH` (Flask 3.1.3, Werkzeug 3.1.9, Flask-WTF 1.2.2,
  SQLAlchemy 2.1.8, Alembic 1.20.1, Requests 2.34.2, Waitress 3.0.2, pytest 9.2.0); ruff 0.16.3 e
  mypy 2.3.1 de um ambiente de validação local. Versões completas em [environment.md](environment.md).
- Docker Desktop: engine 29.1.2 linux/amd64, Compose v2.40.3-desktop.1, curl 8.18.0. Imagem base
  `python:3.12-slim`, dependências instaladas de `fixtures/web/requirements.txt` (19 pins).

## Comandos e resultados

| Gate | Comando | Resultado |
| --- | --- | --- |
| G3 | `python -m pytest tests/test_flask_reference_core.py tests/test_flask_reference_security.py tests/test_flask_reference_persistence.py tests/test_flask_reference_files.py tests/test_flask_reference_http.py tests/test_flask_reference_background.py tests/test_flask_reference_operation.py` | 1ª execução: 45 passed, 1 failed (ver correções). Após correção: 46 passed. Após a revisão do contrato background: **48 passed**, exit 0. |
| G6 | `ruff check .` | 1ª execução: 3 erros em arquivos novos (I001, E501, F401). Após correção: **All checks passed**. |
| G6 | `mypy` (config do repositório: scripts, generators, runtime) | **Success: no issues found in 13 source files**. |
| — | `mypy --ignore-missing-imports evidence/flask-backend-agent/fixtures/web` | **Success: no issues found in 8 source files**. |
| — | `mypy --ignore-missing-imports tests/test_flask_reference_*.py` | **Success: no issues found in 8 source files**. |
| G1 | `python scripts/validate_all.py` | OK: 34 agentes, 272 skills, 11 MCPs. |
| G1 | `python scripts/run_evaluations.py` | OK: 1628 definições de casos em 306 componentes; comportamento não executado. |
| G1 | `python scripts/check_links.py` | OK: links internos válidos. |
| G2 | `python -m pytest -q -p no:cacheprovider tests/test_do_agent_runtime.py -k flask` e `tests/test_platform.py::test_inventory_counts_and_statuses` | Após a mudança para experimental: 10 cenários Flask e 1 caso de inventário passaram, exit 0. |
| G5 | [Materialização DEV](behavior/materialization.md), [julgamento isolado](behavior/isolated-judgement.md) e [reteste C11](behavior/c11-retest.md) | Primeira rodada 12/13; C11 passou após correção focal em novo snapshot. Suficiente para candidata experimental, com limites de auditoria do modelo/ferramentas. |
| G6 | `python scripts/scan_secrets.py` | OK: nenhum segredo de alta confiança detectado. |
| G6 | `python -m pytest` (suíte integral) | 1ª execução: 1 failed (`test_power_automate_flowagent_composes_from_confirmed_snapshot_only`), regressão desta frente (ver correções). Após correção: **225 coletados, 224 passed, 1 skipped** (`directory symlinks unavailable` no Windows), exit 0. Essa execução antecedeu a correção de background; a repetição integral posterior foi interrompida por lentidão no Windows, sem resultado final. |
| G4 | Ensaio Docker (seção abaixo) | Comprovado após uma correção no `wsgi.py`. |

Ainda não concluídos: `validate_paths.py --require-changelog` sobre o commit final e
G7 (checks remotos e revisão humana). A suíte integral verde antecede a correção de
background e a promoção experimental; o CI da PR deve verificá-las em conjunto.

### Correções feitas durante a validação

1. `tests/test_flask_reference_files.py`: o teste não fechava a resposta *streamed* do download.
   No Windows o handle aberto impede remover o arquivo substituído e o upload seguinte retornava
   500. Correção: `response.close()` antes do segundo upload. Código da aplicação inalterado; em
   Windows, um download concorrente ainda pode impedir a remoção do arquivo antigo (o container
   Linux não tem essa restrição).
2. `ruff`: ordem de imports em `test_flask_reference_core.py`, import não usado em
   `test_flask_reference_operation.py` e linha longa em `test_flask_reference_http.py`.
3. `fixtures/web/wsgi.py`: no primeiro ensaio Docker, o log de acesso não aparecia. O logger
   `reference.access` emite em INFO, mas o entrypoint operacional não configurava logging e o root
   ficava em WARNING; os testes passavam porque elevam o nível manualmente. O `wsgi.py` agora chama
   `logging.basicConfig(level=INFO)`. Segundo ensaio comprovou o log.
4. `plugins/do-agent/runtime/do_agent.py`: a suíte integral falhou em
   `test_power_automate_flowagent_composes_from_confirmed_snapshot_only`. O mesmo teste passa sobre
   a base `25ad8d5` (cópia via `git archive HEAD`), logo a regressão veio desta frente: o resolvedor
   de dependências transitivas lança na primeira skill indisponível e `_profile_readiness` passou a
   relatar um único blocker em vez de todos. Correção: resolver cada dependência raiz separadamente
   e acumular blockers sem duplicar. O teste não foi alterado. Depois: teste aprovado, 10 testes
   `-k flask` do runtime aprovados, suíte integral verde, ruff e mypy limpos.
5. Revisão posterior de `fixtures/web/background.py`: uma mensagem com `job_id` válido podia trocar
   dono/item/correlação, e entregas simultâneas podiam executar o handler duas vezes. Dois testes
   novos reproduziram as falhas antes da correção. O worker agora compara a mensagem ao ledger e
   reserva a execução por atualização condicional atômica. Os oito testes de background e os
   **48 testes Flask** passaram após a mudança; ruff, mypy, inventário, casos estruturais, links e
   scan de segredos passaram. Um worker interrompido deixa o job em `running` para reconciliação
   manual; uma fila real exigiria reserva com prazo.

## Ensaio Docker (T32, G4)

Em `evidence/flask-backend-agent/fixtures/web/`, projeto Compose isolado `flaskref-g4`, publicação só
em `127.0.0.1:8000`. `SECRET_KEY` (token de 48 bytes) e `DEMO_PASSWORD` (token de 18 bytes) foram
gerados com `secrets` do Python apenas em variáveis do shell; não foram gravados em arquivo nem no Git.
O cookie jar temporário ficou fora do repositório e foi removido.

| Passo | Comando | Resultado observado |
| --- | --- | --- |
| Build | `docker compose -p flaskref-g4 build` | Built, exit 0. |
| Migração | `docker compose -p flaskref-g4 run --rm web flask --app app init-db` (duas vezes) | `Initialized synthetic database` nas duas; idempotente. |
| Subida | `docker compose -p flaskref-g4 up -d` | Container iniciado, exit 0. |
| Saúde | `curl -i http://127.0.0.1:8000/health` | `HTTP/1.1 200 OK`, `{"status":"ok"}`, `X-Request-Id` gerado. |
| Correlação | `X-Request-ID: g4-rehearsal-0001` / `X-Request-ID: bad id!` | Valor válido devolvido; inválido substituído por id gerado. |
| Login | `POST /login` com senha errada / sem CSRF / correto | 401 / 400 / 200 `{"ok":true}`. |
| Criação | `POST /api/items` `{"name":"g4-persisted-item"}` com cookie e `X-CSRFToken` | `201 CREATED`, `Location: /api/items/1`. |
| Leitura | `GET /api/items/1` | 200 `{"id":1,"name":"g4-persisted-item","owner":"alice"}`. |
| Recriação | `docker compose -p flaskref-g4 down` seguido de `up -d` | Container removido e recriado, volume mantido. |
| Persistência | `GET /api/items/1` após recriação | 200, mesmo item; anônimo recebe 401. |
| HEALTHCHECK | `docker inspect --format '{{.State.Health.Status}}'` | `healthy`. |
| Usuário | `docker exec flaskref-g4-web-1 id` | `uid=10001(reference)`, não root. |
| Logs | `docker compose -p flaskref-g4 logs web` | `Serving on http://0.0.0.0:8000` (Waitress) e linhas `reference.access:GET /api/items/1 200 correlation_id=...`. |
| Logs sem segredos | busca literal dos valores gerados e de `cookie`/`password`/`csrf` | `SECRET_KEY` e `DEMO_PASSWORD` ausentes; nenhuma das palavras presente. |
| Limpeza | `docker compose -p flaskref-g4 down -v --rmi local` | Container, rede, volume e imagem do projeto removidos; nada restou com o nome `flaskref-g4`. |

`compose logs` só mostra o container atual: as linhas de login e criação ficaram no container
removido, então o log de acesso foi observado nas requisições após a recriação. O cache de build
do BuildKit não foi apagado para não afetar o Docker global. O Docker Desktop não foi parado.

## Matriz requisito → evidência

| Requisito | Evidência nesta validação | Estado |
| --- | --- | --- |
| FLK-01 | Instruções/workflow e [avaliação cega](behavior/isolated-judgement.md). | Planejamento e recusas observados em 13 casos; sem execução em cliente. |
| FLK-02 | `validate_all.py`, [composition.md](composition.md), testes de runtime. | Candidata experimental compõe e resolve em projeto DEV sintético; catálogo e manifestos coerentes. |
| FLK-03 | `handoffs.yaml` e casos isolados C03–C05. | Handoffs observados para Infra, UI/UX e Database; destinatários planned não ativados. |
| FLK-04 | [skill-authoring.md](skill-authoring.md); `run_evaluations.py` valida definições; casos isolados. | Conteúdo e decisões técnicas observados; avaliação não executou projeto cliente. |
| FLK-05 | `test_flask_reference_core.py` (API, página, factory, blueprint, isolamento). | Comprovado por pytest. |
| FLK-06 | Testes core/operation (erros definidos, 500 sem traceback); upstream com erros estáveis. | Comprovado por pytest. |
| FLK-07 | `test_flask_reference_persistence.py`; `init-db` idempotente no container. | Comprovado por pytest e Docker. |
| FLK-08 | `test_flask_reference_security.py`; Docker: anônimo 401, senha errada 401. | Comprovado por pytest e Docker. |
| FLK-09 | Testes security/files (CSRF, cookies, upload); Docker: login sem CSRF 400. | Comprovado por pytest e Docker. |
| FLK-10 | 48 testes executáveis; transporte HTTP/background simulados; 13 casos com [julgamento](behavior/isolated-judgement.md) e reteste C11. | Evidência suficiente para candidata experimental; modelo exato/chamadas internas não auditáveis. |
| FLK-11 | Ensaio Docker: Waitress, HTTP loopback, dados após recriação, saúde, logs. | Comprovado neste ensaio local. |
| FLK-12 | [runbook.md](runbook.md) distingue localhost/LAN/VPN/internet/HTTPS/proxy; publicação só em 127.0.0.1. | Documentado; nenhuma rede real alterada. |
| FLK-13 | Correção de dependências transitivas e cenários de runtime em [composition.md](composition.md); composição/resolve DEV sintético. | Candidata experimental materializa agente e 21 skills; distribuição e checks remotos pendentes. |
| FLK-14 | Este registro, docs, CHANGELOG e evidência comportamental. | Pendente: PR, checks remotos e revisão humana. |

## Limites

- Avaliação comportamental em tarefas isoladas registrada; modelo exato e chamadas internas não foram expostos para auditoria. A primeira rodada teve 12/13, C11 passou após correção focal em novo snapshot. Casos YAML, sozinhos, validam estrutura e não respostas.
- Background e integração HTTP são simulados: não há prova de broker, worker nem serviço externo.
- Docker só em loopback com dados sintéticos: sem LAN, VPN, internet, proxy ou HTTPS reais; o
  Waitress serve HTTP e `APP_ENV=operational` (cookie `Secure`) não foi exercitado atrás de TLS.
- Sem backup, rotação de logs, escala ou varredura de conteúdo de uploads.
- A suíte integral verde antecede os dois testes novos de background. Após a correção, os 48 testes
  Flask passaram; a repetição integral local foi interrompida por lentidão. Conferir o gate remoto
  sobre o commit antes da revisão humana.

## Promoção para active — 2026-11-06

Validação focal após a mudança: 11 testes passaram (`tests/test_do_agent_runtime.py tests/test_platform.py -k 'flask or inventory_counts_and_statuses'`), incluindo compose/resolve e inventário; `validate_all.py` aprovou 34 agentes, 272 skills e 11 MCPs; Ruff dos testes afetados passou. A execução reutilizou o ambiente existente, sem reinstalar os pacotes Flask removidos na limpeza.

O responsável informou que revisou a PR #62 e autorizou preparar a promoção na mesma PR, deixando sua aceitação para o diff final. Catálogo, manifesto do agente e 21 manifestos de skills foram alinhados para active. Os registros experimentais acima e os julgamentos comportamentais permanecem históricos, com suas limitações. A promoção mantém production_access=false, permissões e handoffs; não exige nova aplicação de cliente nem autoriza deploy em PROD. Os checks remotos do commit anterior de0127c passaram; os checks do novo commit devem passar antes da aceitação.
