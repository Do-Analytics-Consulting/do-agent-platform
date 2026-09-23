---
name: natural-key-strategy
description: Aplica Natural Key Strategy na Do Analytics. Use quando a demanda envolver natural key strategy, sua revisão ou evidências.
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

## Entrada

Identificadores candidatos, fonte, estabilidade, classificação, relações e requisitos de integração.

## Saída

Matriz de estabilidade, decisão de uso, evidências de unicidade e riscos de mudança.

## Limites

Não usar CPF, e-mail ou outro dado sensível como chave por conveniência. Não acessar PROD, credenciais ou conexões.
