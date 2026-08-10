---
name: python-performance
description: Mede, diagnostica e melhora desempenho Python com baseline, profiling, benchmarks, memória, I/O e prevenção de regressão. Use quando houver latência, throughput, custo ou consumo de memória a investigar.
---

# Python Performance

## Entrada

Confirme sintoma mensurável, carga representativa, ambiente, orçamento de latência/custo, dados autorizados, hipótese inicial e critérios de aceite.

## Procedimento

1. Reproduza o problema e registre baseline: versão, hardware, configuração, volume, percentis, taxa de erro e consumo de memória relevantes.
2. Formule hipótese e escolha o instrumento apropriado: profiler para CPU, medição de alocação para memória, tracing/telemetria para I/O e benchmark controlado para comparação.
3. Identifique o maior gargalo antes de otimizar. Diferencie CPU, I/O, banco/rede, serialização, contenção e algoritmo.
4. Faça a menor mudança que preserve legibilidade e corretude. Escolha concorrência somente após entender limites de I/O, CPU, segurança e estado compartilhado.
5. Compare contra o mesmo cenário, registre variância e valide que resultado funcional, tipos e segurança permanecem corretos.
6. Adicione benchmark ou métrica de regressão para hot paths estáveis; não transforme microbenchmark em KPI de produção.

## Critérios bloqueantes

- Não declare ganho sem baseline comparável e evidência reproduzível.
- Não cacheie dados sensíveis, mutáveis ou sem política de invalidação.
- Não altere paralelismo, recursos de produção ou limite de custo sem aprovação humana.

## Saída

Entregue diagnóstico, baseline e método, mudança proposta/implementada, comparação, testes, evidências, riscos, premissas e próximos passos.

## Referência

Leia [measurement-guide.md](references/measurement-guide.md) antes de escolher profiler ou interpretar benchmark.

## Limites

Atue em desempenho Python, sem mudar capacidade de produção ou dados de cliente sem autorização. Faça handoff de banco, infraestrutura, observabilidade ou arquitetura distribuída quando a causa estiver fora do processo Python.
