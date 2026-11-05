---
name: flask-templates
description: Renderizar páginas Jinja com herança, escape, URLs e recursos estáticos Flask. Use para interfaces no servidor e integração segura de dados com JavaScript.
---

# Templates Jinja em Flask

## Entrada

Contrato da página, dados confiáveis/não confiáveis, templates/base existentes, endpoints e limite de responsabilidade visual.

## Procedimento técnico

1. Usar render_template com arquivos HTML em templates; organizar base e blocos conforme estrutura existente e namespace de blueprint quando necessário.
2. Manter regra de negócio fora do template; passar modelo de apresentação mínimo e não expor objeto de config ou usuário completo.
3. Preservar autoescape para HTML; não marcar dado externo com safe/Markup. Escape HTML não valida URLs nem torna conteúdo seguro em todo contexto.
4. Gerar links com url_for e atributos entre aspas; validar esquemas/destinos não confiáveis antes do template.
5. Transferir dados para JavaScript com tojson em contexto apropriado; não concatenar texto externo em script ou innerHTML. Usar DOM/textContent para texto.
6. Testar saída com tags maliciosas e links estáticos; alterações visuais/acessibilidade exigem contrato UI/frontend e verificação correspondente.

## Exemplo mínimo ou ensaio de decisão

Bloco mínimo testa autoescape de HTML e serialização JSON para script com dado hostil. Arquivos reais devem usar base.html/extends e url_for para assets; render_template_string aqui reduz a fixture, não substitui organização de projeto.

```python
from flask import Flask, render_template_string

app = Flask(__name__)
hostile = "<script>alert(1)</script>"
with app.app_context():
    html = render_template_string("<p>{{ text }}</p>", text=hostile)
    js = render_template_string('<script>const data = {{ data|tojson }};</script>', data={"text": hostile})
assert hostile not in html and "&lt;script&gt;" in html
assert hostile not in js and r"\u003cscript\u003e" in js
```

## Verificação

Executar asserts e teste HTTP da página real, incluindo vazio/erro de formulário e recurso estático ausente. Inspecionar HTML sem concluir segurança apenas por aparência.

## Falhas e critérios bloqueantes

Bloquear safe em conteúdo externo, URL javascript: e segredo no modelo de apresentação. Não desligar autoescape para corrigir markup de entrada.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Integração Jinja/Flask; aparência e comportamento complexo → UI/frontend. CSRF → flask-forms-csrf. Escape não substitui sanitizador de HTML rico quando esse requisito existe. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F04 — javascript](https://flask.palletsprojects.com/en/stable/patterns/javascript/)
- [F15 — templating](https://flask.palletsprojects.com/en/stable/templating/)
