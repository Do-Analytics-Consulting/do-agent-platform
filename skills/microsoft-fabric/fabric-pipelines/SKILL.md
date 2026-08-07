---
name: fabric-pipelines
description: Projetar, criar, revisar, executar e diagnosticar pipelines do Data Factory no Microsoft Fabric, incluindo atividades, dependências, parâmetros, expressões, conexões, triggers, retry, timeout, concorrência, monitoramento e reprocessamento. Usar para orquestração de Copy jobs, Dataflows, notebooks e SQL. Não usar para concentrar transformação que pertence ao workload executado.
---

# Fabric Pipelines

## Fluxo obrigatório

1. Confirmar cliente, ambiente, pipeline, dependências, SLA, janela, identidade, conexões e aceite.
2. Inspecionar definição e execuções recentes antes de editar ou reenviar.
3. Modelar o DAG, contratos de atividade e caminhos de sucesso, falha, timeout e cancelamento. Ler [references/pipeline-operations.md](references/pipeline-operations.md).
4. Parametrizar valores por ambiente e validar tipos/expressões; não fixar IDs, paths, segredos ou endpoints de PROD.
5. Definir retry somente para falha transitória, com limite e backoff; erro de schema, qualidade ou permissão deve bloquear.
6. Garantir idempotência no workload chamado e estabelecer watermark/checkpoint fora de estado ambíguo.
7. Antes de iniciar, verificar run ativo ou recente. Capturar o run iniciado e monitorá-lo até estado terminal ou timeout operacional.
8. Validar destinos, contagens, dependências e evidências; reprocessar somente o menor escopo seguro.

## Regras

- Pipeline orquestra; transformação permanece em Copy job, Dataflow, notebook ou SQL adequado.
- Não tratar `Succeeded` da atividade como prova de qualidade do dado.
- Não repetir pipeline inteiro quando apenas uma partição/atividade pode ser retomada com segurança.
- Desabilitar schedule ou cancelar run somente com impacto, owner e retomada confirmados.
- Separar falha de plataforma, capacidade, conexão, permissão, schema, qualidade e lógica.

## Evidência mínima

Versão da definição, parâmetros efetivos sem segredos, identidade, run ID, tempos por atividade, tentativas, volumes, watermark, estado do destino, erro acionável, smoke test e plano de retomada/rollback.

## Entrada

Objetivo, contexto do cliente, ambiente, pipeline e atividades autorizadas, fontes/destinos, dependências, gatilho, parâmetros, janela de execução, SLA/SLO e critérios de aceite.

## Saída

Pipeline ou especificação versionável, testes de execução/retry/replay, documentação, logs e evidências, riscos, premissas, decisões e handoffs.

## Limites

Encaminhar transformação ao workload correspondente, capacidade a `fabric-capacity`, acesso a `fabric-security` e promoção a `fabric-cicd`. Não publicar ou alterar schedule em PROD sem aprovação.

## Fontes

- Microsoft Learn: [Fabric decision guide](https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-pipeline-dataflow-spark)
- Microsoft Learn: [CI/CD for Data Factory pipelines](https://learn.microsoft.com/en-us/fabric/data-factory/cicd-pipelines)
