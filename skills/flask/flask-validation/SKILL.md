---
name: flask-validation
description: Validar parâmetros, JSON, limites e regras de domínio na fronteira Flask antes de efeitos. Use para entradas ausentes, tipos incorretos e valores de borda.
---

# Validação de entrada Flask

## Entrada

Contrato de campos obrigatórios/opcionais, tipos, limites, normalização permitida e política de erro sem dados sensíveis.

## Procedimento técnico

1. Separar origem da entrada: path, query, cabeçalho, JSON ou formulário. Escolher parser explícito para não misturar request.values.
2. Verificar mídia e sintaxe antes do esquema; exigir objeto quando o contrato é objeto. Definir política de campos desconhecidos.
3. Checar presença, tipo e intervalo antes de converter; em Python bool também é int por herança, portanto contrato inteiro estrito precisa distinguir ambos.
4. Aplicar normalização documentada e regras de domínio, sem fazer coerção silenciosa que altere intenção. Não usar validação como autorização.
5. Retornar erro estável com campo/código e não ecoar segredo. Só encaminhar dados validados ao serviço e testar que falha não dispara efeito.

## Exemplo mínimo ou ensaio de decisão

Exemplo mínimo de limite inteiro estrito do contrato; o adaptador HTTP ainda precisa mapear ValueError para resposta acordada e distinguir mídia/sintaxe.

```python
def validate_count(payload):
    if not isinstance(payload, dict) or "count" not in payload:
        raise ValueError("count.required")
    value = payload["count"]
    if type(value) is not int or not 1 <= value <= 100:
        raise ValueError("count.range")
    return value

assert validate_count({"count": 1}) == 1
assert validate_count({"count": 100}) == 100
for bad in (None, [], {}, {"count": True}, {"count": "1"}, {"count": 0}, {"count": 101}):
    try:
        validate_count(bad)
    except ValueError:
        pass
    else:
        raise AssertionError(f"accepted invalid input: {bad!r}")
```

## Verificação

Executar asserts e incluir testes HTTP com corpo ausente, array em vez de objeto, campo extra, JSON malformado e Content-Type incorreto.

## Falhas e critérios bloqueantes

Bloquear persistência antes da validação ou coerção de true para 1. Campo desconhecido não pode alterar atributo sensível por atribuição em massa.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

JSON/parâmetros; formulários/CSRF → flask-forms-csrf; arquivos → flask-file-handling. Validação não substitui constraints do banco. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F01 — quickstart](https://flask.palletsprojects.com/en/stable/quickstart/)
- [F07 — web-security](https://flask.palletsprojects.com/en/stable/web-security/)
