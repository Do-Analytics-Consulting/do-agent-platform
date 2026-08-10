# Medição de desempenho Python

## Escolha do método

- CPU: use profiler determinístico ou amostragem para localizar funções quentes.
- Memória: compare pico e crescimento após carga repetida; investigue referências retidas.
- I/O: meça tempo de espera, chamadas externas, pool e timeout, não apenas tempo total.
- Benchmark: controle versões, warm-up, entrada e número de repetições; reporte distribuição, não só melhor execução.

## Interpretação

Otimize após identificar o gargalo dominante. Uma melhoria local pode piorar legibilidade, memória ou custo; documente o trade-off.

## Fonte

- Python profiler: https://docs.python.org/3/library/profile.html
