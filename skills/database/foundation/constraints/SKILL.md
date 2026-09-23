---
name: constraints
description: Aplica Constraints na Do Analytics. Use quando a demanda envolver constraints, sua revisão ou evidências.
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

## Entrada

Regra de negócio, entidades, dados existentes, nulidade e volume.

## Saída

Matriz regra-constraint, exemplos válidos/inválidos, precheck, risco e aceite.

## Limites

Encaminhar invariantes físicos à tecnologia selecionada. Não acessar PROD, credenciais ou conexão.
