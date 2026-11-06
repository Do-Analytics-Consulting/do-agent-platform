---
name: flask-app-factory
description: Montar instâncias Flask com configuração injetável, extensões init_app e registro determinístico de rotas. Use para eliminar estado global de aplicação e isolar testes.
---

# Factory de aplicação Flask

## Entrada

Pacote e ponto de entrada existentes, fontes de configuração, extensões já escolhidas e diferenças entre instâncias de teste.

## Procedimento técnico

1. Criar create_app(test_config=None) que instancia Flask e carrega configuração antes de inicializar extensões.
2. Importar objetos de extensão desacoplados da app e chamar init_app(app). Confirmar no contrato da extensão se seu estado pertence a app.extensions; nunca colocar conexão ou usuário na extensão global.
3. Registrar blueprints, handlers e comandos uma vez por instância, durante a factory; não registrar rotas na primeira requisição.
4. Devolver app sem iniciar servidor, migrar banco ou fazer chamada externa. Resolver imports circulares por montagem local e current_app onde contexto é legítimo.
5. Testar duas factories na mesma execução e inspecionar config, rotas e recursos para detectar vazamento.

## Exemplo mínimo ou ensaio de decisão

Exemplo mínimo abaixo demonstra configuração e estado de uma extensão sintética por instância; não substitui a integração de uma extensão real.

```python
from flask import Flask

class Marker:
    def init_app(self, app):
        app.extensions["marker"] = {"label": app.config["LABEL"]}

marker = Marker()

def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(LABEL="default")
    if test_config is not None:
        app.config.update(test_config)
    marker.init_app(app)
    return app

a = create_app({"TESTING": True, "LABEL": "a"})
b = create_app({"TESTING": True, "LABEL": "b"})
a.extensions["marker"]["label"] = "changed"
assert a.config["LABEL"] == "a" and b.config["LABEL"] == "b"
assert b.extensions["marker"]["label"] == "b"
assert a.extensions["marker"] is not b.extensions["marker"]
```

## Verificação

Executar o bloco Python no ambiente isolado do projeto. Depois testar a extensão real escolhida e confirmar ausência de acesso externo no import.

## Falhas e critérios bloqueantes

Bloquear se a factory inicia serviço, compartilha conexão de teste ou depende de configuração lida no import. Falha de init_app deve impedir startup, sem retornar app parcial.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Montagem somente; precedência/validação de configuração pertence a flask-configuration. Não transformar factory em framework de plugins. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F02 — appfactories](https://flask.palletsprojects.com/en/stable/patterns/appfactories/)
