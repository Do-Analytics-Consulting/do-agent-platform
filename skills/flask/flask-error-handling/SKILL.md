---
name: flask-error-handling
description: Traduzir erros Flask em respostas HTTP estáveis e registrar falhas sem expor internos. Use para 404/405/500, handlers e preservação de semântica HTTP.
---

# Erros HTTP em Flask

## Entrada

Consumidores API/página, erros de domínio previstos, política de envelope, logging e dono de rollback.

## Procedimento técnico

1. Mapear exceções esperadas a códigos estáveis; registrar handlers específicos antes de considerar handler amplo.
2. Manter código e headers de HTTPException ao mudar corpo. Um handler Exception deve preservar HTTPException para não converter 404/405 em 500.
3. Tratar 404/405 de roteamento na app quando blueprint não pode identificá-los. Separar resposta JSON de página conforme contrato explícito.
4. No erro inesperado, registrar diagnóstico em destino autorizado e retornar mensagem genérica com identificador seguro. Debugger nunca integra resposta operacional.
5. Deixar rollback com unidade de trabalho e fechamento no teardown; não declarar sucesso em handler que apenas ocultou exceção.

## Exemplo mínimo ou ensaio de decisão

Bloco mínimo comprova 404/405 preservados e 500 genérico. PROPAGATE_EXCEPTIONS=False é explícito para testar resposta HTTP em TESTING; em outros testes pode ser desejável propagar para diagnóstico.

```python
import logging
from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException

app = Flask(__name__)
app.config.update(TESTING=True, PROPAGATE_EXCEPTIONS=False)
logger = logging.getLogger(app.name)
logger.handlers = [logging.NullHandler()]
logger.propagate = False  # exemplo não emite diagnóstico interno no terminal

@app.get("/broken")
def broken():
    raise RuntimeError("internal-detail")

@app.errorhandler(HTTPException)
def http_error(error):
    response = error.get_response()
    response.data = app.json.dumps({"error": error.name})
    response.content_type = "application/json"
    return response

@app.errorhandler(500)
def internal_error(error):
    return jsonify(error="internal_error"), 500

client = app.test_client()
assert client.get("/absent").status_code == 404
response = client.post("/broken")
assert response.status_code == 405 and "GET" in response.headers["Allow"]
response = client.get("/broken")
assert response.status_code == 500 and response.json == {"error": "internal_error"}
assert b"internal-detail" not in response.data and b"Traceback" not in response.data
```

## Verificação

Executar bloco, conferir Allow e corpo sem mensagem interna. No projeto, capturar log sanitizado e verificar estado persistido após erro.

## Falhas e critérios bloqueantes

Bloquear handler que sempre devolve 200, perde headers ou vaza repr/traceback. Log de exceção também precisa de controle de acesso e sanitização.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Tradução HTTP e integração de erros; rollback → flask-persistence; coleta/retenção → observabilidade. Não engolir exceções de programação silenciosamente. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F05 — errorhandling](https://flask.palletsprojects.com/en/stable/errorhandling/)
