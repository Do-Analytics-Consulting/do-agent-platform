# Fronteiras de erro Python

## Modelo recomendado

- Validação: informe o campo/regra sem ecoar dado sensível.
- Domínio: exponha erro estável que o chamador sabe resolver.
- Integração: preserve a causa internamente, normalize o contrato externo e registre contexto seguro.
- Defeito inesperado: propague para o handler de topo, gere correlação e não invente recuperação.

## Retry

Use somente quando há evidência de transitoriedade e a ação é idempotente ou possui chave de deduplicação. Defina timeout total; retry infinito é falha de disponibilidade, não resiliência.

## Fonte

- Python tutorial — errors and exceptions: https://docs.python.org/3/tutorial/errors.html
