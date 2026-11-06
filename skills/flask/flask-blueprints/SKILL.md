---
name: flask-blueprints
description: Organizar rotas, endpoints, templates e recursos estáticos com Blueprint e registro na factory. Use para modularizar HTTP ou corrigir colisões e prefixos de URL.
---

# Blueprints Flask

## Entrada

Rotas atuais, nomes públicos de endpoints, prefixos esperados, consumidores de url_for e recursos/templates existentes.

## Procedimento técnico

1. Agrupar views por responsabilidade HTTP, criar Blueprint com nome único e importar suas views antes do registro.
2. Registrar na factory com url_prefix explícito; revisar mudanças em URLs e em endpoint qualificado blueprint.view.
3. Usar url_for com endpoint qualificado ou relativo dentro do blueprint. Atualizar redirecionamentos, templates e testes consumidores.
4. Conferir precedência de templates e namespace de caminhos para evitar substituição acidental; usar endpoint static do blueprint quando configurado.
5. Inspecionar app.url_map e testar método/prefixo. Erros de roteamento 404/405 sem blueprint identificado exigem handler no nível da app.

## Exemplo mínimo ou ensaio de decisão

Exemplo com prefixo e resolução de endpoint. A ausência da rota sem prefixo é uma parte intencional do contrato.

```python
from flask import Blueprint, Flask, url_for

bp = Blueprint("inventory", __name__)

@bp.get("/items/<int:item_id>")
def detail(item_id):
    return {"id": item_id}

app = Flask(__name__)
app.register_blueprint(bp, url_prefix="/api")
with app.test_request_context():
    assert url_for("inventory.detail", item_id=7) == "/api/items/7"
client = app.test_client()
assert client.get("/api/items/7").json == {"id": 7}
assert client.get("/items/7").status_code == 404
assert client.post("/api/items/7").status_code == 405
```

## Verificação

Executar o bloco e conferir URLs geradas; em refatoração, comparar mapa antes/depois e atualizar todos os consumidores.

## Falhas e critérios bloqueantes

Bloquear colisão de endpoint, registro tardio ou alteração silenciosa de URL pública. Blueprint não é subaplicação com config isolada.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Modularidade HTTP; decisões de domínio são de flask-architecture, configuração isolada exige instâncias próprias. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F03 — blueprints](https://flask.palletsprojects.com/en/stable/blueprints/)
