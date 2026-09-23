---
name: surrogate-key-strategy
description: Aplica Surrogate Key Strategy na Do Analytics. Use quando a demanda envolver surrogate key strategy, sua revisão ou evidências.
---

# Surrogate Key Strategy

## Decisão

Usar surrogate key quando a identidade técnica precisa sobreviver à mudança da chave natural, integrar fontes ou versionar histórico; ela não substitui a regra de unicidade do negócio.

## Procedimento

1. Documentar o identificador de negócio e a constraint que o protege.
2. Justificar a surrogate por histórico, integração, tamanho de chave ou desacoplamento.
3. Definir mapeamento e recuperação de colisão; encaminhar geração e importação físicas à tecnologia selecionada.
4. Planejar a migração com coexistência entre chaves, backfill e rollback.
5. Não prescrever mecanismo físico ou sintaxe.

## Entrada

Identificador de negócio, histórico, fontes, volume e estratégia de carga.

## Saída

Decisão, mapeamento chave natural-surrogate, risco de colisão e plano de migração.

## Limites

Não expor identificadores sensíveis nem executar migração, conexão ou escrita em PROD.
