---
name: fabric-notebooks
description: Criar, revisar, executar e diagnosticar notebooks Microsoft Fabric para PySpark, Spark SQL e engenharia de dados, incluindo parâmetros, runtime, Lakehouse binding, bibliotecas, escrita Delta, idempotência, jobs e observabilidade. Usar para transformação programática ou distribuída e falhas de execução de notebook. Não usar para orquestração geral, transformação low-code ou consulta Warehouse fora de notebook.
---

# Fabric Notebooks

## Fluxo obrigatório

1. Confirmar contexto, ambiente, notebook e Lakehouse autorizados, objetivo, entradas, saídas, volume, runtime e aceite.
2. Se o notebook existir, ler definição e dependências antes de editar. Preservar formato, metadata e binding suportados pelo artefato.
3. Selecionar runtime, linguagem e recurso com base no workload; não copiar versão corrente da documentação como regra permanente.
4. Estruturar configuração, leitura, transformação, escrita e validação em unidades claras. Consultar [references/notebook-operations.md](references/notebook-operations.md).
5. Parametrizar ambiente, caminhos e comportamento. Resolver identidade e recursos por contexto autorizado, sem IDs ou segredos fixos.
6. Tornar a escrita idempotente; definir batch/watermark, estratégia de commit, rejeições e reconciliação.
7. Antes de iniciar job, verificar execuções recentes/ativas para evitar duplicidade. Após iniciar, capturar identificador e monitorar o mesmo job.
8. Validar resultado no destino, logs e métricas; produzir evidência e handoff quando a causa pertencer a capacidade, segurança ou orquestração.

## Regras

- Não deixar segredo ou dado sensível em célula, output, checkpoint, log ou arquivo versionado.
- Não usar notebook como pipeline, runbook ou depósito de células manuais sem contrato.
- Não repetir submissão após resposta ambígua; descobrir o estado primeiro.
- Preferir transformações DataFrame/Spark nativas; evitar coleta grande no driver e conversão para processamento local.
- Limitar ações exploratórias e evitar leitura irrestrita de tabelas grandes.

## Evidência mínima

Versão/definição alterada, parâmetros, runtime, binding, job observado, duração, contagens de entrada/saída/rejeição, watermark, validações, logs relevantes e rollback.

## Entrada

Objetivo, contexto do cliente, ambiente, notebook e runtime autorizados, parâmetros, fontes/destinos, dependências, volume, frequência, orçamento de capacidade e critérios de aceite.

## Saída

Notebook ou especificação versionável, testes de execução e qualidade, documentação, logs e evidências, riscos, premissas, decisões e handoffs.

## Limites

Encaminhar DAG e agenda a `fabric-pipelines`, layout de tabela a `fabric-lakehouse`, saturação a `fabric-capacity` e permissão a `fabric-security`. Encerrar sessão ou job alheio exige confirmação explícita; PROD exige fluxo de aprovação.

## Fontes

- Microsoft Learn: [Fabric Data Engineering](https://learn.microsoft.com/en-us/fabric/data-engineering/)
- Microsoft Learn: [Spark development and monitoring](https://learn.microsoft.com/en-us/fabric/data-engineering/spark-best-practices-development-monitoring)
- Microsoft Learn: [Job concurrency and queue monitoring](https://learn.microsoft.com/en-us/fabric/data-engineering/job-concurrency-queue-monitoring)
