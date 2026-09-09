# Padrões de Copy job

## Seleção do modo

| Modo | Pré-condição | Risco |
|---|---|---|
| Full | Dataset cabe na janela e substituição é controlada | Custo, indisponibilidade e duplicação |
| Incremental | Chave/watermark confiável e replay definido | Perda por empate, atraso ou relógio |
| Replicação | Origem/conector suporta semântica necessária | Deletes, ordem e consistência eventual |

## Watermark

Definir coluna, precisão, timezone, empate, atraso tolerado e armazenamento do checkpoint. Avançar watermark apenas depois de commit e reconciliação. Para timestamp não único, combinar com chave estável ou usar intervalo sobreposto com deduplicação.

## Schema drift

Classificar coluna adicionada, removida, renomeada, tipo alterado ou nulabilidade. Mudança incompatível bloqueia e gera evidência. Auto-mapping não substitui contrato; mapping posicional é frágil.

## Reconciliação

Comparar contagem e, quando possível, totais/hash por partição ou lote. Registrar lidos, escritos, atualizados, removidos e rejeitados. Explicar diferenças esperadas por filtro ou mudança de grão.

## Recuperação

Em falha parcial, descobrir estado do destino, último lote confirmado e watermark persistido. Reexecutar intervalo mínimo seguro. Não apagar destino inteiro para resolver uma partição sem análise e aprovação.

## Diagnóstico

- Conexão: identidade, gateway, rede e expiração.
- Fonte: throttling, limite, query e snapshot inconsistente.
- Destino: schema, permissão, bloqueio e espaço/capacidade.
- Dados: conversão, caracteres, tamanho e rejeições.
- Performance: paralelismo, tamanho/quantidade de arquivos e concorrência.
