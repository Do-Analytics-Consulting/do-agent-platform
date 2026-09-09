---
name: python-naming
description: Define ou revisa nomes Python para módulos, APIs, tipos, funções, variáveis e constantes, preservando clareza e compatibilidade. Use em desenho de API, refatoração, revisão ou padronização de pacote Python.
---

# Python Naming

## Entrada

Confirme público-alvo do código, API pública versus interna, convenções existentes, compatibilidade requerida, escopo de rename e aceite.

## Procedimento

1. Identifique termos de domínio aprovados e reaproveite-os de forma consistente; evite sinônimos para o mesmo conceito.
2. Aplique convenções Python: módulos e funções em `snake_case`, classes em `CapWords`, constantes em `UPPER_CASE`, e prefixo `_` apenas para contrato interno.
3. Nomeie por intenção e unidade de abstração. Prefira verbos para ações, substantivos para valores/tipos e predicados claros para booleanos.
4. Preserve palavras-chave de API e nomes publicados. Planeje alias, depreciação, migração e busca de referências antes de renomear interface pública.
5. Evite abreviação opaca, `data`, `manager`, `utils` e nomes que escondem efeito colateral ou unidade de medida.
6. Execute testes, lint e busca de imports/documentação para evidenciar que o rename não quebrou consumidores.

## Critérios de qualidade

- O nome permite entender responsabilidade sem abrir a implementação.
- O mesmo conceito usa o mesmo nome em código, teste, configuração e documentação.
- Renomeações públicas têm compatibilidade ou breaking change explicitamente aprovado.

## Saída

Entregue glossário curto quando necessário, diff de rename, plano de compatibilidade, testes, evidências, riscos, premissas e handoffs.

## Referência

Leia [naming-conventions.md](references/naming-conventions.md) para convenções e revisão de compatibilidade.

## Limites

Não imponha inglês, abreviações ou breaking changes sem decisão do projeto. Não altere consumidores externos, PROD ou contratos publicados sem aprovação humana.
