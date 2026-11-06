---
name: flask-request-lifecycle
description: Gerir request, g, current_app, hooks, teardown e comandos CLI Flask. Use para recursos por contexto e fechamento garantido sem compartilhar proxies entre threads ou workers.
---

# Contextos e ciclo da requisição Flask

## Entrada

Recursos abertos por request/comando, pontos de erro, hooks existentes, dono de transação e comportamento de encerramento esperado.

## Procedimento técnico

1. Distinguir app context de request context; g dura pelo app context atual e não é cache global, sessão de usuário ou transporte para worker.
2. Adquirir recurso de forma preguiçosa no contexto adequado e guardar referência contextual; não guardar conexão em módulo global.
3. Usar before_request para preparação/checagem, after_request para resposta e teardown_appcontext/teardown_request para liberação. Teardown precisa suportar recurso nunca inicializado.
4. Separar commit/rollback do fechamento; teardown não transforma toda requisição em commit. Tratar erro de fechamento sem mascarar falha original.
5. Comando app.cli.command tem contexto de app; código fora desse fluxo precisa contexto explícito. Background recebe identificadores/dados e cria contexto próprio quando necessário.
6. Testar caminho com exceção, app context sem request e CLI; não acessar request fora do contexto nem confiar em ordem de teardown de recursos independentes.

## Exemplo mínimo ou ensaio de decisão

Exemplo sintético prova fechamento após exceção e comando CLI com contexto. Não abre banco; um recurso real exige teste de erro/rollback próprio.

```python
import click
from flask import Flask, current_app, g

app = Flask(__name__)
app.config["LABEL"] = "cli-ok"
closed = []

@app.teardown_appcontext
def close_resource(error):
    resource = g.pop("resource", None)
    if resource is not None:
        closed.append(resource)

@app.cli.command("show-label")
def show_label():
    click.echo(current_app.config["LABEL"])

try:
    with app.app_context():
        g.resource = "synthetic"
        raise RuntimeError("failure")
except RuntimeError:
    pass
assert closed == ["synthetic"]
with app.app_context():
    assert "resource" not in g
assert closed == ["synthetic"]
result = app.test_cli_runner().invoke(args=["show-label"])
assert result.exit_code == 0 and result.output.strip() == "cli-ok"
```

## Verificação

Executar asserts; observar que teardown ocorre também após exceção e que CLI usa current_app sem inventar request. Adicionar teste sem recurso adquirido.

## Falhas e critérios bloqueantes

Bloquear commit automático no teardown, uso de request em worker ou recurso global compartilhado. Fora de contexto deve haver erro explícito, sem falso objeto vazio.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Lifecycle Flask; transação → flask-persistence; logs → flask-observability; jobs → flask-background-tasks. Não transferir contexto de request como mecanismo de autorização. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F12 — appcontext](https://flask.palletsprojects.com/en/stable/appcontext/)
- [F13 — reqcontext](https://flask.palletsprojects.com/en/stable/reqcontext/)
- [F14 — cli](https://flask.palletsprojects.com/en/stable/cli/)
