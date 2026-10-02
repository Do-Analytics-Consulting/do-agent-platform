---
name: constraints
description: Traduz invariantes de dados em constraints com precheck de violações e validação específica da engine.
---

# Constraints

## Decisão

Expressar invariantes do dado com `NOT NULL`, `CHECK`, `UNIQUE`, PK ou FK quando forem estáveis e pertencem ao armazenamento; regras de processo ou entre conjuntos exigem desenho próprio.

## Procedimento

1. Traduzir cada regra em predicado, escopo e momento de verificação.
2. Preferir constraint nomeada para rastreabilidade e diagnóstico.
3. Avaliar dados existentes, nulidade, custo de validação e lock antes de adicionar restrição.
4. Usar expand → backfill → validate → contract para tornar coluna obrigatória ou regra nova compatível.
5. Encaminhar sintaxe, nulidade e validação física à tecnologia selecionada.

## Exemplo de decisão

Se `pedido.numero` é único por cliente, a regra candidata é unicidade de `(cliente_id, numero)`, não de `numero` isolado. Registrar se `cliente_id` ou `numero` pode ser nulo e contar duplicatas e nulos na população existente antes da alteração. Uma surrogate PK não substitui essa regra de negócio. Se houver violações, reconciliar os dados e preservar o contrato atual; só depois planejar a validação física e seu impacto de lock na engine escolhida.

## Entrada

Regra de negócio, entidades, dados existentes, nulidade e volume.

## Saída

Matriz regra-constraint, exemplos válidos/inválidos, precheck, risco e aceite.

## Limites

Encaminhar invariantes físicos à tecnologia selecionada. Não acessar PROD, credenciais ou conexão.

## Referências

- [PostgreSQL Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) e [SQL Server Unique and Check Constraints](https://learn.microsoft.com/en-us/sql/relational-databases/tables/unique-constraints-and-check-constraints): nulidade e validação de unicidade variam por engine.
