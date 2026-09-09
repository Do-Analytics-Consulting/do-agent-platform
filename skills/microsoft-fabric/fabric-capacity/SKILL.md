---
name: fabric-capacity
description: Analisar capacidade Microsoft Fabric, consumo, concorrência, filas, throttling, custo e confiabilidade para workloads de engenharia de dados. Usar para investigar lentidão, dimensionar, planejar janelas e recomendar escala ou otimização baseada em métricas. Não usar para comprar SKU, alterar capacidade ou pausar ambiente sem aprovação e ownership administrativo.
---

# Fabric Capacity

## Fluxo obrigatório

1. Confirmar ambiente, capacidade/workspaces, janela, workloads, SLA, sintomas, custo e owner.
2. Coletar baseline e período afetado antes de recomendar mudança; separar pico, tendência e incidente.
3. Correlacionar consumo, throttling, fila, concorrência, duração e volume por workload com [references/capacity-analysis.md](references/capacity-analysis.md).
4. Classificar a causa provável: código/query, layout de dados, agenda, concorrência, configuração ou insuficiência real de capacidade.
5. Priorizar otimização e redistribuição de janela quando sustentadas por evidência; estimar efeito e risco de escalar.
6. Definir alerta, owner, limite, resposta e critério de retorno.
7. Validar depois da mudança comparando a mesma métrica e janela; documentar custo e risco residual.

## Regras

- Capacidade é compartilhada; não analisar workload isolado sem concorrência e janela.
- Não usar média para esconder pico ou percentil para esconder consumo sustentado.
- Não escalar como primeiro remédio nem prometer ganho linear.
- Não congelar preço, SKU ou limite em texto estático; consultar informação vigente.
- Pausar, retomar ou redimensionar é ação administrativa com impacto e aprovação.

## Evidência mínima

Período, baseline, métricas, workloads concorrentes, volume, hipótese, alternativas, estimativa de custo, mudança proposta, resultado comparável e rollback.

## Entrada

Objetivo, contexto do cliente, ambiente, capacidade autorizada, janela de análise, workloads, métricas disponíveis, SLA/SLO, restrições de custo e critérios de aceite.

## Saída

Diagnóstico e plano de capacidade, testes ou medições comparativas, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Encaminhar otimização Spark a `fabric-notebooks`, SQL a `fabric-warehouse`, schedule a `fabric-pipelines` e compra/administração ao owner da plataforma.

## Fontes

- Microsoft Learn: [Reliability in Fabric](https://learn.microsoft.com/en-us/fabric/security/reliability-fabric)
- Microsoft Learn: [Job concurrency and queue monitoring](https://learn.microsoft.com/en-us/fabric/data-engineering/job-concurrency-queue-monitoring)
