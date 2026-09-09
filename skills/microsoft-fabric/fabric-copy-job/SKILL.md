---
name: fabric-copy-job
description: Projetar, configurar, executar e diagnosticar Copy jobs do Microsoft Fabric para cópia completa, incremental, replicação e movimentação entre fontes e destinos. Usar para ingestão com pouca transformação, watermark, schema mapping, monitoramento e reconciliação. Não usar para transformação complexa, streaming ou orquestração multiatividade.
---

# Fabric Copy Job

## Fluxo obrigatório

1. Confirmar cliente, ambiente, fonte, destino, conexão, identidade, volume, frequência, SLA e aceite.
2. Inspecionar schema, chave/watermark, capacidade do conector e estado de cargas anteriores.
3. Selecionar cópia completa, incremental ou replicação e documentar a semântica com [references/copy-patterns.md](references/copy-patterns.md).
4. Definir mapping, schema drift, deletes, late data, rejeições e checkpoint.
5. Verificar idempotência e comportamento após timeout ou falha parcial antes de executar.
6. Executar somente por conexão autorizada; acompanhar o mesmo run e não duplicar submissão.
7. Reconciliar origem/destino, validar watermark e disponibilização ao consumidor.

## Regras

- Usar Copy job para movimento e transformação leve; encaminhar regra complexa a Dataflow, notebook ou SQL.
- Não usar coluna de data como watermark sem garantir ordenação, precisão e tratamento de empate.
- Não converter schema incompatível ou erro em nulo silenciosamente.
- Não considerar sucesso do job como prova de completude.
- Não expor credencial nem copiar dado para área sem classificação e owner.

## Evidência mínima

Origem/destino, modo, mapping, watermark inicial/final, run ID, registros/bytes lidos e escritos, rejeições, duração, reconciliação e plano de replay.

## Entrada

Objetivo, contexto do cliente, ambiente, fonte e destino autorizados, modo de carga, chave ou watermark, volume, frequência, dados sensíveis e critérios de aceite.

## Saída

Configuração ou plano de cópia versionável, testes de carga e reconciliação, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Encaminhar DAG a `fabric-pipelines`, transformação a `fabric-dataflow-gen2`/`fabric-notebooks`, tabela destino a `fabric-lakehouse`/`fabric-warehouse` e acesso a `fabric-security`.

## Fontes

- Microsoft Learn: [Copy job activity](https://learn.microsoft.com/en-us/fabric/data-factory/copy-job-activity)
- Microsoft Learn: [Fabric decision guide](https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-pipeline-dataflow-spark)
