---
name: schema-evolution
description: Planeja mudanças compatíveis de schema e critérios de transição entre versões sem assumir uma engine.
---

# Schema Evolution

## Decisão

Definir o contrato de dados de cada versão e a condição observável para avançar entre expansão, migração e contração. Uma mudança de nome ou tipo publicada não é segura só porque o DDL executa.

## Procedimento

1. Inventariar leitores, escritores, versões simultâneas e invariantes do contrato antigo e novo.
2. Expandir sem interromper o contrato antigo; definir qual campo é fonte de verdade e como escritas durante a transição serão reconciliadas.
3. Planejar backfill retomável por lotes, com chave de progresso e tratamento de linhas alteradas durante a execução.
4. Comparar dados e comportamento dos consumidores: declarar população, contagem de ausentes/divergentes e limiar aceito antes da mudança.
5. Contrair só após comprovar que nenhum leitor ou escritor autorizado depende do contrato antigo. Se a remoção perder dados, exigir plano de recuperação testado, não chamar um DDL inverso de rollback.
6. Encaminhar sintaxe, locks, transações e validação física à skill da engine selecionada.

## Exemplo de decisão

Ao substituir `pedido.status_legado` por `pedido.status_codigo`, manter ambos durante a transição. Neste exemplo, o legado continua fonte de verdade: novas escritas atualizam os dois campos no mesmo fluxo, e o backfill só confirma uma linha se ela não mudou desde a leitura; linhas concorrentes voltam à fila. A aplicação antiga lê o legado e a nova pode ler o código após a reconciliação. Avançar à validação quando o backfill alcançar a população definida; avançar à contração somente com zero valores sem mapeamento, zero divergências não justificadas e inventário de consumidores antigos vazio. Se isso falhar, manter o contrato antigo e interromper a contração.

## Entrada

Contrato atual, consumidores, produtores, volume, compatibilidade, janela e critérios de aceite.

## Saída

Plano por versão com fonte de verdade, matriz de consumidores, regra de reconciliação, critérios de avanço/parada, evidência de validação, reversão ou recuperação, riscos e aceite.

## Limites

Não produzir DDL ou executar backfill sem engine, ambiente e aprovação autorizados. Não acessar banco, credenciais ou PROD.

## Referências

- [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html): expansão, migração e contração de interfaces publicadas.
- [PostgreSQL ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html) e [SQL Server ALTER TABLE](https://learn.microsoft.com/en-us/sql/t-sql/statements/alter-table-transact-sql): a validação e os locks dependem da engine e da operação.
