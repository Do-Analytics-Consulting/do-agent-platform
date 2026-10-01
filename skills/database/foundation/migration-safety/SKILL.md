---
name: migration-safety
description: Prepara runbooks de migração com prechecks, limites de parada, evidências e recuperação por etapa.
---

# Migration Safety

## Decisão

Converter o plano de evolução em um runbook executável pelo responsável autorizado. Distinguir reversão de código/schema, retomada do backfill e recuperação de dados: operações destrutivas podem não ser reversíveis.

## Procedimento

1. Para cada etapa, registrar responsável, pré-condição, comando ou artefato versionado, janela, sinal de sucesso, limite de parada e ação de falha.
2. Antes de executar, verificar compatibilidade das versões, integridade e volume dos dados, espaço, impacto de lock e possibilidade real de restauração no ambiente autorizado.
3. Executar backfill com checkpoint persistido e idempotência definida; especificar como retomar sem duplicar nem perder atualizações concorrentes.
4. Validar contagens, invariantes e consumidores contra uma baseline declarada. Sem evidência, parar antes da contração.
5. Documentar reversão para etapas ainda compatíveis; para descarte ou conversão com perda, exigir retenção dos dados antigos e ensaio de recuperação, com decisão humana antes do ponto sem retorno.
6. Encaminhar transações, comandos, locks, backup e restore à skill da engine e ao operador autorizado.

## Exemplo de gate

Na migração de `pedido.status_legado` para `pedido.status_codigo`, registrar antes do lote a quantidade de pedidos elegíveis e valores sem mapeamento. Após cada lote, guardar último identificador confirmado e contagens processadas; se surgirem valores sem mapeamento ou divergências, parar e manter as duas colunas. A remoção de `status_legado` requer inventário sem consumidores antigos, reconciliação concluída, retenção ou cópia recuperável testada e aprovação humana. Recriar a coluna vazia não recupera seus valores.

## Entrada

Contrato, mudança pretendida, dependências, volume, janela, riscos e critérios de aceite.

## Saída

Runbook por etapa com responsáveis, prechecks, checkpoints, limites de parada, validação, reversão ou recuperação testada, evidências e aceite.

## Limites

Não executar migration, backup ou DDL sem engine, ambiente e aprovação humana. Não acessar banco, credenciais ou PROD.

## Referências

- [Evolutionary Database Design](https://martinfowler.com/articles/evodb.html): scripts versionados e validação da migração no fluxo de entrega.
- [PostgreSQL ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html) e [SQL Server ALTER TABLE](https://learn.microsoft.com/en-us/sql/t-sql/statements/alter-table-transact-sql): operações semelhantes podem ter custos, locks e formas de validação diferentes.
