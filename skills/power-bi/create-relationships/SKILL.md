---
name: create-relationships
description: Cria e revisa relacionamentos entre tabelas do modelo semântico — cardinalidade, direção de filtro, bidirecional, inativos. Use quando a demanda envolver ligar tabelas, corrigir caminho ambíguo ou decidir 1:many vs muitos-para-muitos.
---

# Create Relationships

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de criar o relacionamento.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Verificar se o esquema já é estrela (`design-star-schema`) antes de ligar tabelas — relacionamento não conserta modelo mal desenhado.
4. Criar seguindo o padrão abaixo (1:many, direção única); só desviar com justificativa escrita.
5. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
6. Bloquear destruição ou produção até aprovação humana.
7. Encaminhar itens fora do escopo por handoff.
8. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Padrão default

**1:many, filtro de sentido único** (dimensão → fato). Qualquer desvio disso precisa de motivo escrito.

- **Bidirecional é perigoso.** Cria caminho de filtro ambíguo com 3+ tabelas em jogo; o DAX escolhe caminho de forma não-determinística e números ficam imprevisíveis. Nunca ligar bidirecional só pra "sincronizar slicer" — isso é anti-padrão canônico, sincroniza slicer pelo painel Sync Slicers.
- **Precisa de comportamento bidirecional numa conta só?** Usa `CROSSFILTER(tabela1[col], tabela2[col], BOTH)` dentro de `CALCULATE`, não ativa no nível do modelo inteiro.
- **Muitos-para-muitos entre dimensões** (sem lado "1" claro) é cheiro de código — adiciona dimensão-ponte com chave surrogate, torna os dois lados 1:many.
- **Relacionamento inativo**: usar com moderação, ativar por medida com `USERELATIONSHIP`. Preferir dimensão role-playing duplicada quando vai ter muita medida usando o papel alternativo.
- **Sem caminho circular.** Quando o Power BI avisa "caminho ambíguo", conserta o modelo — não ignora o aviso.

## Verificação antes e depois

Antes de criar ou alterar, inventariar o grão dos dois lados, tipo de dado, nulidade, valores distintos e chaves sem correspondência. Não resolver duplicidade no lado `1` com muitos-para-muitos sem primeiro decidir se a origem precisa de dimensão, bridge ou tratamento upstream.

Depois da alteração, testar pelo menos: total de uma medida-base, filtro de uma dimensão, membro sem fato, fato sem dimensão e medidas que usam relacionamento inativo. `Assume referential integrity` só pode ser habilitado em cenário DirectQuery suportado e com evidência de integridade na fonte; não é uma otimização genérica.

## Entrada

Objetivo, contexto do cliente, ambiente, tabelas/colunas envolvidas, cardinalidade pretendida, artefatos autorizados, restrições e critérios de aceite.

## Saída

Relacionamento(s) criado(s) com cardinalidade e direção documentadas, teste confirmando ausência de caminho ambíguo, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em criar/revisar relacionamento. Não redesenhar esquema (`design-star-schema`), não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

SQLBI — *Bidirectional relationships and ambiguity in DAX*, *Relationships in Power BI*, *Different options to model many-to-many*. Microsoft Learn — [Model relationships](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationships-understand), [many-to-many relationship guidance](https://learn.microsoft.com/en-us/power-bi/guidance/relationships-many-to-many) e *Composite model guidance*.
