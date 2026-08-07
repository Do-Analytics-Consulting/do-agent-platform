---
name: create-dax-measures
description: Escreve medidas DAX corretas e performáticas para Power BI/Fabric — modelo mental de contexto, VAR, iteradores, time intelligence e padrões prontos. Use quando a demanda envolver criar, revisar ou corrigir medidas DAX.
---

# Create DAX Measures

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de criar a medida.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Escrever a medida seguindo o modelo mental abaixo; validar contra os anti-padrões antes de entregar.
4. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
5. Bloquear destruição ou produção até aprovação humana.
6. Encaminhar itens fora do escopo por handoff (nomenclatura/padrão de formatação → `power-bi-dax-standard`; organização em pastas de exibição → `organize-measures`).
7. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Modelo mental

- **Padrão é medida, não coluna calculada.** Coluna calculada só quando o valor precisa existir linha a linha (agrupamento, chave de relacionamento). Coluna calculada congela no contexto do refresh — não reage a slicer/time intelligence.
- **Contexto de filtro** (o que tá visível: visual, slicer, `CALCULATE`) é diferente de **contexto de linha** (iteração linha a linha: coluna calculada, `SUMX`/`FILTER`/`ADDCOLUMNS`).
- **`CALCULATE` e `CALCULATETABLE`** avaliam expressões em contexto de filtro modificado; `CALCULATE` também faz *context transition* quando há contexto de linha. Consequência prática: uma medida chamada dentro de um iterador pode provocar essa transição por linha; medir antes de otimizar.
- Abrir medida não-trivial com `VAR` quando melhora clareza ou evita reavaliar a mesma expressão no fluxo lógico. `VAR` não é garantia de ganho físico de performance: validar no modelo e no contexto de consulta reais.

```dax
Sales YoY % =
VAR CurrentSales = [Sales]
VAR PriorSales   = CALCULATE([Sales], SAMEPERIODLASTYEAR('Date'[Date]))
RETURN
    DIVIDE(CurrentSales - PriorSales, PriorSales)
```

## Iteradores vs agregadores

`SUM(col)` sempre que possível — é 1 scan do Storage Engine. `SUMX` só quando a expressão por linha não existe como coluna pronta; cada medida referenciada dentro de `SUMX` dispara context transition a cada linha.

```dax
-- Ruim: coluna já existe, iteração é desperdício
Total = SUMX(Sales, Sales[Amount])   -- devia ser SUM(Sales[Amount])

-- Certo: precisa de multiplicação linha a linha
Revenue = SUMX(Sales, Sales[Qty] * Sales[Price])
```

## Time intelligence

Fora de escopo aqui — medida de YTD/MTD/YoY/período customizado é `create-time-intelligence`. Pré-requisito comum: tabela Date contígua marcada como date table (ver `create-calendar-tmdl`).

## Padrões prontos (copiar e adaptar)

Assumem tabela `'Date'` contígua marcada como date table.

```dax
-- Divisão segura (sempre, nunca IF/0)
[Margin %] = DIVIDE ( [Profit], [Sales Amt] )

-- % do total (remove só o filtro da dimensão, mantém slicer)
[% of Total] = DIVIDE ( [Sales Amt], CALCULATE ( [Sales Amt], ALL ( 'Product' ) ) )

-- Ranking
[Product Rank] = RANKX ( ALL ( 'Product'[Product] ), [Sales Amt],, DESC, DENSE )

-- Valor selecionado (trata explicitamente o caso "vários selecionados")
[Selected Region] = SELECTEDVALUE ( 'Region'[Region], "All regions" )

-- Status via SWITCH
[Status] =
  VAR v = [Margin %]
  RETURN SWITCH ( TRUE (), v >= 0.2, "Good", v >= 0.1, "Watch", "Bad" )
```

## BLANK e erro

`BLANK + número = número`; `BLANK / número = BLANK`; `BLANK * número = BLANK` — assimétrico, `1 - A/B` não é `(B-A)/B`. Guardar resultado em `VAR` antes de fazer aritmética, testar com `ISBLANK` no original. `COALESCE([M], 0)` para fallback explícito; retornar `0` só quando matemática downstream depende disso (ex.: subtração onde blank-como-zero enganaria).

## Anti-padrões — recusar

- `IF([Den]=0, BLANK(), [Num]/[Den])` → `DIVIDE([Num], [Den])`.
- `EARLIER` em coluna calculada → substituir por `VAR` capturando o valor da linha atual.
- `IFERROR(...)` pra engolir erro → corrigir a causa raiz (`DIVIDE`, `SELECTEDVALUE`, `COALESCE`). `IFERROR` força scan extra do Storage Engine.
- `FILTER(tabela, condição)` dentro de `CALCULATE` quando um filtro booleano resolve — `FILTER` materializa a tabela inteira, filtro booleano escaneia só a coluna.
- Coluna calculada que "precisa" reagir a slicer/visual — impossível, tá congelada no refresh. É medida.

## Entrada

Objetivo, contexto do cliente, ambiente, tabela Date confirmada (marcada, contígua), artefatos autorizados, restrições e critérios de aceite.

## Saída

Medida(s) DAX com Format String definido, testes de contexto/totais, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em criar/revisar medidas DAX. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Não cobre nomenclatura/formatação (`power-bi-dax-standard`) nem organização em Display Folders (`organize-measures`). Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

SQLBI (Russo & Ferrari) — *The Definitive Guide to DAX*, `DIVIDE`, `BLANK`, `DISTINCTCOUNT`/`DISTINCTCOUNTNOBLANK`, context transition, `KEEPFILTERS`. Microsoft Learn — [CALCULATE](https://learn.microsoft.com/pt-br/dax/calculate-function-dax) e DAX best practices. `daxpatterns.com`. `dax.guide`.
