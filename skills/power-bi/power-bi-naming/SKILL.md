---
name: power-bi-naming
description: Nomenclatura de objetos do modelo (tabela, coluna, workspace) e ambiente — não é nomenclatura de medida DAX (isso é power-bi-dax-standard). Use quando a demanda envolver nomear tabela, coluna, workspace, semantic model ou dimensão role-playing.
---

# Power BI Naming

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de nomear.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Nomear seguindo o padrão abaixo, por tipo de objeto.
4. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
5. Bloquear destruição ou produção até aprovação humana.
6. Encaminhar itens fora do escopo por handoff (nome de medida DAX → `power-bi-dax-standard`).
7. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Padrão por tipo de objeto

**Tabela do modelo**: singular, nome de negócio, sem prefixo `Dim`/`Fact`/`vw` (isso é detalhe de implementação do Power Query, não aparece no modelo). `Customer`, `Sales`, `Date`. Dimensão role-playing duplicada usa nome de papel claro: `Order Date`, `Ship Date`.

**Coluna**: espaço e proper case (`Sales Amount`, não `SalesAmt`). Evitar abreviação, exceto universal (`ID`, `USD`).

**Coluna técnica/surrogate**: prefixo `_` (`_CustomerKey`) e ocultar — o prefixo já sinaliza "interno".

**Referência**: medida usa `[Measure]` (sem prefixo de tabela); coluna usa `'Table'[Column]` (sempre qualificada). Contrato visual — leitor distingue medida de coluna à primeira vista.

**Workspace**: `{DOMÍNIO}-{Propósito} [{Estágio}]` — `FIN-Quarterly Financials [Dev]`, `SLS-Pipeline Analytics` (prod, sem sufixo). Evitar "workspace"/"Power BI"/"Fabric"/nome da org no nome — ruído. UI do Fabric trunca nome longo; prod recebe o nome limpo que usuário final vê.

## Anti-padrões — recusar

- `Dim`/`Fact`/`vw` como prefixo de tabela no modelo (pertence só ao Power Query).
- Abreviação tipo Hungarian (`mSlsYTD`, `tblCustomer`).
- Coluna técnica sem prefixo `_` e visível pro usuário final.
- Medida qualificada com tabela (`'Sales'[Total Sales]` em vez de `[Total Sales]`).
- Nome de workspace repetindo "Power BI"/"Fabric" ou nome da org.

## Entrada

Lista de objetos a nomear/renomear (tabela, coluna, workspace), contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Nome(s) definido(s) seguindo o padrão por tipo, tabela de rename se aplicável, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em nomenclatura de objeto de modelo/workspace — não nomeia medida DAX (`power-bi-dax-standard`). Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

SQLBI (Russo & Ferrari) — *The Definitive Guide to DAX*, convenção de nomenclatura. Microsoft Learn — *Implementation Planning: workspaces, content lifecycle*, convenção de nome de workspace/dataflow.
