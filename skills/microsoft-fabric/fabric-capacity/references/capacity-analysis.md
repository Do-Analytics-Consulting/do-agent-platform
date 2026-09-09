# Análise de capacidade

## Coleta mínima

- Capacidade, região, estado e workspaces.
- Janela do sintoma e baseline comparável.
- Operações interativas e background concorrentes.
- Consumo, throttling, fila, duração, falha e volume por workload.
- Mudanças recentes de dados, código, runtime, agenda ou usuários.

## Árvore de diagnóstico

1. **Fila antes de executar:** verificar concorrência, limites e capacidade disponível.
2. **Execução lenta sem fila:** verificar plano/código, layout, volume e dependências.
3. **Vários workloads degradados:** correlacionar pressão compartilhada e schedules.
4. **Um workload regrediu:** comparar versão, volume e baseline próprios.
5. **Throttling sustentado após otimização:** avaliar redistribuição ou escala.

## Recomendações por ordem

1. Corrigir erro, retry ou job duplicado.
2. Reduzir leitura/escrita desnecessária e otimizar layout/query.
3. Ajustar paralelismo e pools/configurações.
4. Distribuir schedules e proteger workloads críticos.
5. Isolar workload quando governança/SLA justificar.
6. Redimensionar capacidade com estimativa e critério de retorno.

## Validação

Comparar antes/depois na mesma janela e volume normalizado: duração, fila, taxa de falha, consumo e impacto nos outros workloads. Mudança que acelera um job e piora o restante não é sucesso global.

## Alertas

Todo alerta precisa de limite, duração, severidade, owner, runbook e condição de encerramento. Evitar alerta em ponto isolado ou sem ação. Registrar incerteza quando métricas estiverem atrasadas ou agregadas.
