---
name: flask-configuration
description: Carregar e validar configuração Flask antes de iniciar extensões, distinguindo defaults, ambiente e overrides de teste. Use para startup previsível sem segredos em código.
---

# Configuração Flask

## Entrada

Nomes e tipos das variáveis, ambientes suportados, fontes autorizadas e campos obrigatórios por perfil; não solicitar valores secretos.

## Procedimento técnico

1. Inventariar app.config e leituras no import; mover leitura dependente de ambiente para factory antes de init_app.
2. Definir precedência explícita: defaults seguros, fonte externa autorizada, override de teste por último. Não aceitar config arbitrária de request.
3. Usar loader existente; from_prefixed_env interpreta valores via JSON por padrão, portanto validar tipo após carregamento e não usar bool("false").
4. Validar campos obrigatórios e coerência do perfil antes de inicializar banco/cliente. Erro nomeia campo ausente, sem revelar valor.
5. Separar TESTING de ambiente operacional e DEBUG de acesso permitido. Não usar FLASK_ENV removido como seletor de ambiente.
6. Testar fonte ausente, valor malformado e duas instâncias; não imprimir app.config nem usar fallback operacional de segredo.

## Exemplo mínimo ou ensaio de decisão

Bloco reduzido exemplifica validação e precedência de override sem acessar variáveis reais. A chave sintética demonstra apenas contrato de tipo/presença, não é segredo adequado para implantação.

```python
from flask import Flask

def create_configured_app(overrides):
    app = Flask(__name__)
    app.config.from_mapping(DEBUG=False, FEATURE_ENABLED=False)
    app.config.update(overrides)
    if not isinstance(app.config.get("SECRET_KEY"), str) or not app.config["SECRET_KEY"]:
        raise ValueError("SECRET_KEY required")
    if type(app.config["FEATURE_ENABLED"]) is not bool:
        raise ValueError("FEATURE_ENABLED must be bool")
    return app

a = create_configured_app({"SECRET_KEY": "synthetic-test-only", "TESTING": True})
b = create_configured_app({"SECRET_KEY": "synthetic-test-only", "FEATURE_ENABLED": True})
assert a.config["FEATURE_ENABLED"] is False and b.config["FEATURE_ENABLED"] is True
for invalid in ({}, {"SECRET_KEY": "synthetic-test-only", "FEATURE_ENABLED": "false"}):
    try:
        create_configured_app(invalid)
    except ValueError as error:
        assert "synthetic-test-only" not in str(error)
    else:
        raise AssertionError("startup should fail")
```

## Verificação

Executar asserts; no projeto usar monkeypatch para fontes externas e confirmar que init_app não ocorre quando a validação falha.

## Falhas e critérios bloqueantes

Bloquear segredo obrigatório ausente, DEBUG operacional ou valor com tipo incorreto. Não converter configuração incompleta em app parcialmente funcional.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Política e startup de config; montagem → flask-app-factory; cookies → flask-session-security; armazenamento de segredos é contrato do ambiente, sem leitura de arquivos proibidos. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F09 — config](https://flask.palletsprojects.com/en/stable/config/)
