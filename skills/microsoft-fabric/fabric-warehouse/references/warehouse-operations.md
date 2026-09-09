# Operações de Warehouse

## Modelagem

Definir grão antes das colunas. Usar chave de negócio para reconciliação e surrogate key quando o modelo exigir. Dimensionar tipos por semântica e volume. Tratar SCD, late-arriving dimensions e fatos corrigidos explicitamente.

## Ingestão

| Cenário | Candidato | Validar |
|---|---|---|
| Arquivos em storage | COPY INTO/BULK equivalente suportado | Formato, tamanho, rejeições, credencial |
| Transformação dentro do Warehouse | CTAS ou INSERT SELECT | Transação, distribuição física, swap |
| Orquestração visual | Pipeline/Copy job | Mapping, lote, monitoramento |
| Consulta sem persistir | OPENROWSET/atalho suportado | Custo, schema e disponibilidade |

Evitar trickle DML para volumes grandes. Agrupar lotes e reconciliar antes de publicar.

## Performance

1. Obter baseline e janela afetada.
2. Identificar queries longas/consumidoras e pressão do pool.
3. Comparar leitura remota, cache, CPU, duração e frequência.
4. Revisar projeção, filtros, joins, estatísticas, tipos e layout.
5. Considerar clustering apenas por predicados seletivos e após medir.
6. Reexecutar workload comparável e verificar impacto global.

Não prescrever índice não suportado, hint legado, trigger ou feature de outro engine. Consultar matriz atual do Fabric antes de gerar DDL.

## Mudança de tabela

Para troca via CTAS, validar schema, contagem, permissões e consumidores; manter nome alternativo até smoke test; executar rename/swap somente se suportado; planejar recuperação. DDL pode não reverter mutação de dados já consumida.

## Diagnóstico

- Resultado recente ausente em Query Insights pode refletir atraso/retention ou permissão.
- Query lenta com baixa CPU pode estar esperando recurso; correlacionar pressão.
- Alta leitura remota pode indicar layout/filtro/cache, não necessariamente falta de capacidade.
- Falha de carga requer revisar arquivos rejeitados e conversões antes de repetir.
