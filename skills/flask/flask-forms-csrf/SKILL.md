---
name: flask-forms-csrf
description: Integrar validação de formulário e proteção CSRF Flask-WTF em fluxos com credenciais automáticas. Use em POST de navegador e AJAX com sessão, sem impor cookies a API bearer.
---

# Formulários e CSRF em Flask

## Entrada

Mecanismo de credencial, formulários/métodos mutáveis, extensão instalada/versão e contrato de erro de campo/CSRF.

## Procedimento técnico

1. Distinguir autenticação por cookie enviado automaticamente de token explicitamente anexado; documentar ameaça CSRF antes de qualquer isenção.
2. Reusar Flask-WTF escolhido ou mecanismo aprovado do projeto. Inicializar CSRFProtect na factory com segredo externo e habilitar proteção antes de aceitar requests.
3. Renderizar campo csrf_token/hidden_tag nos formulários e transmitir X-CSRFToken em AJAX protegido; não incluir token em URL ou logs.
4. Validar campos e token no POST antes de efeitos; renderizar erros sem perder valores não sensíveis. Nunca repopular senha.
5. Em sucesso aplicar Post/Redirect/Get quando adequado. Handler CSRFError produz resposta sanitizada e status acordado, sem expor token.
6. Testar ausência, token inválido/expirado e token válido no mesmo client/sessão; não desabilitar CSRF em toda suíte para fazer o teste passar.

## Exemplo mínimo ou ensaio de decisão

Exemplo com CSRFProtect demonstra GET com token e POST protegido; segredo é sintético exclusivo do ensaio. Validação de campos e HTML completo ainda precisam de teste no formulário real.

```python
from flask import Flask, jsonify
from flask_wtf.csrf import CSRFProtect, generate_csrf

app = Flask(__name__)
app.config.update(TESTING=True, SECRET_KEY="synthetic-csrf-test-only")
CSRFProtect(app)

@app.get("/form-token")
def form_token():
    return jsonify(csrf_token=generate_csrf())

@app.post("/change")
def change():
    return {"ok": True}

client = app.test_client()
assert client.post("/change").status_code == 400
assert client.post("/change", headers={"X-CSRFToken": "invalid"}).status_code == 400
token = client.get("/form-token").json["csrf_token"]
response = client.post("/change", headers={"X-CSRFToken": token})
assert response.status_code == 200 and response.json == {"ok": True}
```

## Verificação

Executar asserts com Flask-WTF instalado no ambiente isolado. No projeto testar erro de campo preservado, senha não repopulada e cada rota mutável, inclusive AJAX.

## Falhas e critérios bloqueantes

Bloquear token artesanal, isenção global, escrita em GET ou validação CSRF depois do commit. SameSite e CORS não substituem a análise de CSRF.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Formulário e credenciais automáticas; API bearer sem cookie precisa política própria documentada. Extensão citada não obriga instalação em toda API. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F07 — web-security](https://flask.palletsprojects.com/en/stable/web-security/)
- [F16 — csrf](https://flask-wtf.readthedocs.io/en/1.2.x/csrf/)
