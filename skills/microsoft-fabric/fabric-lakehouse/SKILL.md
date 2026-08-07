---
name: fabric-lakehouse
description: Projetar, criar, revisar e operar Lakehouses Microsoft Fabric com tabelas Delta, Files, schemas, cargas incrementais, otimização, retenção e consumo por Spark ou SQL endpoint. Usar para decisões de layout, grão, particionamento, schema evolution, manutenção e qualidade. Não usar para Warehouse puro, DAX, relatório ou movimentação simples que pertença a Copy job.
---

# Fabric Lakehouse

## Fluxo obrigatório

1. Confirmar cliente, ambiente, item autorizado, fonte, consumidor, grão, chave, volume, frequência, retenção e aceite.
2. Inspecionar o Lakehouse, schemas, Tables, Files, shortcuts e dependências antes de propor alteração.
3. Classificar o dado: raw imutável, tabela Delta gerenciada, arquivo de intercâmbio ou shortcut. Ler [references/lakehouse-patterns.md](references/lakehouse-patterns.md) para decisões de escrita e manutenção.
4. Definir contrato de schema, evolução, carga inicial, incrementalidade, deduplicação, late-arriving data e reexecução.
5. Projetar escrita atômica/idempotente e validações de schema, chave, contagem, rejeição e reconciliação.
6. Medir layout e padrão de consulta antes de particionar, otimizar, aplicar V-Order ou compactar.
7. Verificar consumo pelo SQL analytics endpoint, Spark, shortcut ou modelo semântico e registrar suas diferenças.
8. Executar somente por capacidade autorizada; após escrita, reler estado e produzir evidência.

## Regras

- Usar Tables para dados estruturados e transacionais em Delta; usar Files para landing, intercâmbio ou formato ainda não promovido.
- Preservar o recebido na camada raw. Corrigir por nova transformação ou lote, nunca apagando silenciosamente a origem.
- Não particionar por hábito; cardinalidade, volume, pruning e tamanho de arquivo precisam justificar.
- Evitar `overwrite` sem predicado controlado, escrita concorrente sem estratégia e `VACUUM` sem avaliar dependências e retenção.
- Não assumir que comportamento do endpoint SQL e do Spark é idêntico.

## Evidência mínima

Estado anterior, contrato de tabela, plano de carga, métricas antes/depois, registros lidos/escritos/rejeitados, duplicidades, watermark, versão Delta quando disponível, consumidores afetados e rollback.

## Entrada

Objetivo, contexto do cliente, ambiente, Lakehouse e itens autorizados, fonte e consumidores, grão e chaves, volume, frequência, retenção, classificação dos dados e critérios de aceite.

## Saída

Artefato ou especificação de Lakehouse versionável, testes de schema/carga/qualidade, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Encaminhar transformação programática detalhada a `fabric-notebooks`, orquestração a `fabric-pipelines`, acesso a `fabric-security` e serving SQL dedicado a `fabric-warehouse`. Não operar PROD nem remover dados sem aprovação e recuperação comprovada.

## Fontes

- Microsoft Learn: [Fabric Data Engineering](https://learn.microsoft.com/en-us/fabric/data-engineering/)
- Microsoft Learn: [Medallion Lakehouse architecture](https://learn.microsoft.com/en-us/fabric/onelake/onelake-medallion-lakehouse-architecture)
