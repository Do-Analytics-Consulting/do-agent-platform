---
name: data-warehouse-modeling
description: Define fatos, dimensões, grão, histórico e reconciliação para data warehouse analítico, sem assumir produto ou engine.
---

# Data Warehouse Modeling

## Decisão

Partir das perguntas analíticas e declarar o grão de cada fato antes de escolher medidas e dimensões. Use quando o contrato é análise histórica e agregação; transações operacionais e implementação em Fabric, Databricks ou outra engine exigem handoff.

## Procedimento

1. Identificar perguntas, filtros, periodicidade, latência aceitável e fonte de cada evento.
2. Declarar uma frase de grão por fato: evento, snapshot periódico ou processo acumulado. Não misturar linhas de pedido e pedidos no mesmo fato sem regra de agregação.
3. Classificar medidas como aditivas, semiaditivas ou não aditivas e registrar denominador de taxas; definir dimensões conformadas e papéis de datas.
4. Decidir histórico de atributos por dimensão: sobrescrever, preservar versões ou manter evento separado, conforme pergunta e correção retroativa.
5. Definir chaves de origem, tratamento de dimensão tardia/desconhecida, deduplicação e reconciliação de contagens e valores com a fonte.

## Exemplo de decisão

Para analisar receita por produto e mês, uma linha da fato representa um item de pedido confirmado. Quantidade e valor líquido podem ser somados nesse grão; preço unitário não deve ser somado. Se o segmento do cliente precisa refletir a classificação na data da venda, preservar versão histórica da dimensão cliente e testar vendas tardias. Um total por pedido repetido em cada item inflaria a receita e deve ficar fora da fato de itens ou ser alocado por regra aprovada.

## Entregável e aceite

Matriz pergunta–fato–grão–medida–dimensão, política de histórico, linhagem, controles de carga e exemplos de agregação válida/inválida. Aceitar quando uma amostra reconciliar quantidade e valor com a fonte no mesmo recorte temporal e nenhuma medida for somada fora de seu grão.

## Limites e referências

Encaminhar particionamento, carga, armazenamento e semântica física à plataforma escolhida. Ver [Microsoft: modelagem de fatos](https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-fact-tables) e [carga de modelo dimensional](https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-load-tables).
