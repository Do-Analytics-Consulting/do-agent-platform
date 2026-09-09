# Operação de pipelines

## Contrato de atividade

Para cada atividade registrar entrada, saída, dependência, identidade, conexão, timeout, retry, idempotência, métricas e owner. Tornar explícita a condição que habilita a próxima atividade; não depender apenas de encadeamento visual.

## Classificação de falha

| Classe | Exemplos | Ação padrão |
|---|---|---|
| Transitória | throttling, indisponibilidade breve, reset de conexão | Retry limitado com backoff |
| Autenticação/permissão | token, identidade, ACL, role | Bloquear e encaminhar segurança |
| Contrato | schema, tipo, coluna, parâmetro | Bloquear e corrigir versão/contrato |
| Qualidade | duplicidade, contagem, regra de domínio | Quarentenar/bloquear; sem retry cego |
| Capacidade | fila, saturação, throttling sustentado | Medir concorrência e capacidade |
| Lógica | expressão, código, query | Corrigir artefato e retestar |

## Reexecução segura

1. Identificar último checkpoint confirmado.
2. Descobrir se a atividade ambígua escreveu parcialmente.
3. Calcular o menor intervalo/lote seguro.
4. Confirmar idempotência do destino.
5. Reexecutar com novo identificador ligado ao run original.
6. Reconciliar e registrar a decisão.

## Observabilidade

Coletar run ID, status, duração, atividade lenta, tentativas, origem/destino, registros e bytes quando disponíveis, watermark e erro estruturado. Alertas devem indicar owner, severidade e ação. Não registrar segredo, payload sensível ou string de conexão.

## Concorrência

Definir se duas execuções podem sobrepor intervalos. Se não, usar exclusão, fila ou checkpoint confiável. Em fan-out, limitar paralelismo de acordo com origem, destino e capacidade; em fan-in, exigir conclusão e qualidade das partições esperadas.

## Revisão de definição

- Parâmetros possuem tipo, default seguro e validação?
- Conexões e identidades são do ambiente?
- Falha parcial tem caminho acionável?
- Retry pode duplicar escrita?
- Timeout é menor que a janela operacional?
- Schedule conflita com manutenção, refresh ou outros workloads?
- Existe smoke test pós-deploy?
