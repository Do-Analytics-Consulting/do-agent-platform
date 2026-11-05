---
name: flask-testing
description: Construir fixtures app/client/CLI e testes de comportamento Flask com recursos isolados. Use para verificar HTTP, sessão, contexto, erros e integrações controladas.
---

# Testes de aplicações Flask

## Entrada

Comportamentos de aceite, factory existente, recursos externos, versões do ambiente isolado e comandos de reprodução.

## Procedimento técnico

1. Reusar python-testing para organização e isolamento; fixture app chama factory com TESTING e recursos temporários próprios e libera recursos ao terminar.
2. Exercitar requests com test_client em vez de chamar view diretamente quando roteamento, hooks e sessão fazem parte do contrato.
3. Testar CLI com test_cli_runner e contexto somente onde necessário. test_request_context sozinho não executa dispatch ou before_request automaticamente.
4. Cobrir sucesso, erro, borda e efeitos: status/content-type/headers e estado persistido; usar session_transaction apenas para montar estado de sessão explícito, sem substituir todos os testes de login.
5. Isolar transporte externo e registrar que mock não comprova serviço. Para 500 HTTP decidir PROPAGATE_EXCEPTIONS explicitamente; manter teste de diagnóstico separado.
6. Registrar comando, versões, resultado e limites; avaliação YAML de agente não é execução HTTP nem avaliação comportamental do modelo.

## Exemplo mínimo ou ensaio de decisão

Exemplo mínimo usa duas instâncias e dois clientes sem servidor externo. Testes reais devem acrescentar teardown de recursos temporários via fixtures pytest.

```python
from flask import Flask, current_app

def create_app(label):
    app = Flask(__name__)
    app.config.update(TESTING=True, LABEL=label)

    @app.get("/label")
    def label_view():
        return {"label": current_app.config["LABEL"]}

    return app

a, b = create_app("a"), create_app("b")
assert a.test_client().get("/label").json == {"label": "a"}
assert b.test_client().get("/label").json == {"label": "b"}
assert a.test_client().get("/missing").status_code == 404
```

## Verificação

Executar bloco e depois suíte focal do projeto. Repetir com ordem invertida somente se houver suspeita de estado compartilhado; não mascarar falha com skip.

## Falhas e critérios bloqueantes

Bloquear testes dependentes de rede, ordem ou dados reais sem isolamento explícito. ASSERT de status 200 sozinho não prova autorização ou consistência.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Integração Flask de teste; estratégia geral → python-testing; Docker/WSGI tem ensaio separado. Nenhum teste de cliente prova concorrência de múltiplos workers. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F10 — testing](https://flask.palletsprojects.com/en/stable/testing/)
