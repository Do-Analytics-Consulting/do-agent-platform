---
name: natural-key-strategy
description: Verifica se um identificador de negócio é estável, único e seguro para servir de chave.
---

# Natural Key Strategy

## Decisão

Usar chave natural somente se o identificador de negócio for único, estável, não sensível e controlado durante todo o seu ciclo de vida.

## Procedimento

1. Verificar fonte, unicidade, mutabilidade, reutilização e significado do identificador.
2. Avaliar exposição de PII, tamanho, collation e impacto de alteração em referências.
3. Registrar chave alternativa quando uma surrogate for adotada para relacionamentos.
4. Planejar compatibilidade e rollback antes de mudar valor ou formato publicado.
5. Encaminhar unicidade física, collation e DDL à tecnologia selecionada.

## Exemplo de decisão

`contrato.numero` é único apenas dentro de uma organização. O candidato natural é `(organizacao_id, numero)`, nunca `numero` isolado. Antes de adotá-lo como PK, verificar duplicatas, nulos, reutilização após cancelamento e mudanças por renumeração; comparar o custo de propagar essas mudanças às FKs. Se qualquer regra não for garantida durante o ciclo de vida, manter o par como identificador de negócio com controle de unicidade apropriado e escolher outra chave de relacionamento.

## Entrada

Identificadores candidatos, fonte, estabilidade, classificação, relações e requisitos de integração.

## Saída

Matriz de estabilidade, decisão de uso, evidências de unicidade e riscos de mudança.

## Limites

Não usar CPF, e-mail ou outro dado sensível como chave por conveniência. Não acessar PROD, credenciais ou conexões.

## Referências

- [PostgreSQL Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) e [SQL Server Primary and Foreign Key Constraints](https://learn.microsoft.com/en-us/sql/relational-databases/tables/primary-and-foreign-key-constraints): uma chave composta exige unicidade do conjunto, com semântica física validada por engine.
