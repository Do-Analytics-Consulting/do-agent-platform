# Database Workloads: prontidão

A capability `database-workloads` complementa Database Foundation em LOCAL, DEV e HML. Ela propõe modelos portáveis para quatro tipos de carga e exige confirmação explícita antes da composição. O agente próprio recebe quatro skills de workload e quatro skills de Foundation; não recebe skills de PostgreSQL ou SQL Server nem configura MCPs.

O termo `lakehouse` também pode sugerir Microsoft Fabric. A sugestão não ativa Fabric; uma tarefa que peça Fabric explicitamente exige sua confirmação separada.

| Workload | Decisão verificável |
| --- | --- |
| [OLTP](../skills/database/workload/oltp-modeling/SKILL.md) | Limite transacional, invariantes, retry/concorrência e efeitos externos reconciliados. |
| [Data warehouse](../skills/database/workload/data-warehouse-modeling/SKILL.md) | Grão da fato, medidas, histórico de dimensões e reconciliação com a fonte. |
| [Lakehouse](../skills/database/workload/lakehouse-modeling/SKILL.md) | Contrato por camada, duplicatas, atraso, replay, qualidade e linhagem. |
| [Relatório operacional](../skills/database/workload/operational-reporting/SKILL.md) | Frescor, p95, semântica, carga de leitura e revalidação de ações críticas. |

## Aceite da entrega

1. O catálogo e os manifestos marcam agente e quatro skills como `active`; a descoberta mostra `ready` para intenções explícitas de workload.
2. `compose` confirmado materializa o agente e as quatro skills. A capability `database` continua separada e projetos Foundation não recebem workloads por padrão.
3. Casos situacionais distinguem escrita operacional, análise histórica, replay e leitura operacional. O runner valida a estrutura do corpus, não a qualidade de respostas autônomas.
4. Engine, jobs, pipeline, BI visual, conexão e PROD exigem handoff e autorização próprios.
