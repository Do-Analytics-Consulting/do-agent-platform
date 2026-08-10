# Fronteiras de tipagem Python

## Escolha de tipo

- Use `Protocol` quando consumidores dependem de comportamento, não de classe concreta.
- Use `TypedDict` para mapas com chaves conhecidas recebidos de JSON/configuração, após validação de runtime.
- Use união explícita e narrowing em vez de `Any` para estados alternativos.
- Use alias de tipo para conceito de domínio repetido, não para esconder estrutura simples.

## Migração

Tipifique módulos de borda e APIs novas primeiro. Mantenha supressões locais, com causa e remoção planejada; meça a redução sem bloquear correções urgentes.

## Fonte

- Python typing: https://docs.python.org/3/library/typing.html
