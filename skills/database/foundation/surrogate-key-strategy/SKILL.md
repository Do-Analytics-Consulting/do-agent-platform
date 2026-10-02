---
name: surrogate-key-strategy
description: Usa chave surrogate quando histórico ou integração exigem identidade técnica separada da regra de negócio.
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

## Exemplo de decisão

Uma dimensão de cliente mantém versões históricas: o mesmo `cliente_id_negocio` aparece em mais de uma linha ao longo do tempo. Uma chave surrogate identifica cada versão para relacionar fatos à versão correta; o identificador de negócio continua necessário para reconciliar a origem. Exigir regra que impeça períodos de vigência conflitantes e mapeie cada fato à versão válida. Se não há histórico nem mudança de identificador, registrar por que uma chave natural estável não bastaria antes de adicionar a surrogate.

## Entrada

Identificador de negócio, histórico, fontes, volume e estratégia de carga.

## Saída

Decisão, mapeamento chave natural-surrogate, risco de colisão e plano de migração.

## Limites

Não expor identificadores sensíveis nem executar migração, conexão ou escrita em PROD.

## Referências

- [Kimball Dimension Surrogate Keys](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimension-surrogate-key/): versões históricas de uma dimensão requerem identidade de linha distinta do identificador operacional.
