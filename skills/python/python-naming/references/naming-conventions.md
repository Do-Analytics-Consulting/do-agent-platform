# Convenções de nomes Python

## Convenções de código

- Módulo/pacote, função e variável: `snake_case`.
- Classe, exceção e protocolo: `CapWords`.
- Constante de módulo: `UPPER_CASE`.
- Atributo interno: prefixo `_`; evite simular privacidade com convenções contraditórias.

## Perguntas de revisão

- O nome distingue comando de consulta e revela se há efeito colateral?
- Há unidade explícita (`timeout_seconds`, `amount_cents`) e plural para coleção?
- A alteração muda uma API pública, serialização, config ou métrica?

## Fonte

- PEP 8 — naming conventions: https://peps.python.org/pep-0008/#naming-conventions
