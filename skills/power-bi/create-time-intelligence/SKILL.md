---
name: create-time-intelligence
description: Escreve medidas de time intelligence (YTD/MTD/QTD, YoY, período customizado/fiscal) sobre uma tabela Date marcada. Use quando a demanda envolver comparação temporal, acumulados ou calendário fiscal em DAX.
---

# Create Time Intelligence

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de criar a medida de time intelligence.
2. Confirmar pré-requisito: existe tabela Date explícita, contígua e relacionada à fato; confirmar se o modelo usa a experiência clássica marcada como date table ou calendários de time intelligence. Sem uma estratégia validada, parar e encaminhar handoff.
3. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
4. Escrever a medida usando as funções built-in por padrão; só escrever lógica customizada contra coluna-flag quando o calendário for fiscal/4-4-5.
5. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
6. Bloquear destruição ou produção até aprovação humana.
7. Encaminhar itens fora do escopo por handoff.
8. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Pré-requisito (bloqueante)

- Tabela `Date` contígua, 1 linha por dia, sem gap, cobrindo o período de análise e ligada à fato pelo papel de data correto. Para sintaxe clássica, marcar via **Mark as date table**.
- **Auto date/time desligado globalmente** em modelos governados: tabelas ocultas concorrentes favorecem filtros inconsistentes quando alguém usa a hierarquia automática em vez da Date explícita.
- Usar funções de time intelligence no padrão suportado pela função: muitas retornam uma tabela de datas para `CALCULATE`, enquanto `TOTALYTD`/`TOTALMTD`/`TOTALQTD` retornam diretamente uma expressão de medida.

## Padrões (copiar e adaptar)

```dax
-- YTD / MTD / QTD
[Sales YTD] = TOTALYTD ( [Sales Amt], 'Date'[Date] )
[Sales MTD] = TOTALMTD ( [Sales Amt], 'Date'[Date] )
[Sales QTD] = TOTALQTD ( [Sales Amt], 'Date'[Date] )

-- YoY (ano anterior + variação %)
[Sales PY] = CALCULATE ( [Sales Amt], SAMEPERIODLASTYEAR ( 'Date'[Date] ) )
[YoY %]    = DIVIDE ( [Sales Amt] - [Sales PY], [Sales PY] )

-- Média móvel (3 meses; troca -3 por -6/-12)
[Sales 3M MA] =
  AVERAGEX ( DATESINPERIOD ( 'Date'[Date], MAX('Date'[Date]), -3, MONTH ), [Sales Amt] )

-- Running total (prefira WINDOW/OFFSET em modelo grande — FILTER(ALL(...)) materializa a tabela inteira)
[Sales RT] =
  CALCULATE ( [Sales Amt],
    FILTER ( ALL ( 'Date' ), 'Date'[Date] <= MAX ( 'Date'[Date] ) ) )

-- Ativos nos últimos N dias
[Active Customers 90d] =
  CALCULATE ( DISTINCTCOUNT ( Sales[CustomerKey] ),
    DATESINPERIOD ( 'Date'[Date], MAX('Date'[Date]), -90, DAY ) )
```

## Gotcha: SAMEPERIODLASTYEAR vs DATESYTD

`SAMEPERIODLASTYEAR` faz deslocamento lateral na mesma granularidade. `DATESYTD` faz deslocamento hierárquico e pode mudar granularidade — cuidado ao fatiar por dia da semana (compara "YTD até terça" com "YTD até uma data qualquer", não necessariamente terça).

## Calendário fiscal / customizado (4-4-5)

Para ano fiscal que fecha em outro mês, a sintaxe clássica de `TOTALYTD` aceita o parâmetro de encerramento do ano; validar sempre com datas de fronteira. Para 4-4-5, semanas de 53 dias ou regras de comparação por período, usar uma Date com atributos fiscais e uma medida explícita, ou calendário de time intelligence quando a compatibilidade do modelo o suportar. Não presumir que o mesmo deslocamento de data representa o mesmo período de negócio.

Testar contra 1 data conhecida antes de fechar — erro de time intelligence não estoura exceção, só retorna número errado.

## Entrada

Objetivo, contexto do cliente, ambiente, confirmação de que a tabela Date existe e está marcada, artefatos autorizados, restrições e critérios de aceite.

## Saída

Medida(s) de time intelligence com Format String definido, teste comparando resultado contra cálculo manual num período conhecido, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em medidas de time intelligence. Não criar/alterar a tabela Date (`create-calendar-tmdl`), não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

SQLBI (Russo & Ferrari) — *The Definitive Guide to DAX*, context transition. Microsoft Learn — [Implement time-based calculations](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-time-intelligence), [TOTALYTD](https://learn.microsoft.com/pt-br/dax/totalytd-function-dax) e DAX best practices. `daxpatterns.com` — *standard time-related calculations*. `dax.guide`.
