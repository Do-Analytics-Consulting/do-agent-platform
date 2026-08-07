---
name: design-star-schema
description: Desenha o esquema estrela do modelo semântico — fato/dimensão, grão, chave surrogate, dimensões role-playing/junk/degeneradas. Use quando a demanda envolver desenhar ou revisar a forma do modelo de dados Power BI/Fabric.
---

# Design Star Schema

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de desenhar o esquema.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Definir e documentar o grão de cada fato em português simples antes de desenhar qualquer tabela.
4. Desenhar seguindo o modelo mental abaixo; validar contra os anti-padrões antes de entregar.
5. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
6. Bloquear destruição ou produção até aprovação humana.
7. Encaminhar itens fora do escopo por handoff (relacionamentos → `create-relationships`; medidas → `create-dax-measures`).
8. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Modelo mental

- **Padrão é esquema estrela**: 1 fato no centro, dimensões desnormalizadas ao redor. VertiPaq (columnstore com dictionary encoding) é otimizado pra essa forma — menos saltos de relacionamento, cadeia de propagação de filtro mais curta.
- **Evitar snowflake.** Colapsar tabela-pai normalizada (`Categoria → Subcategoria → Produto`) numa dimensão só via merge no Power Query. Exceção: dimensão enorme raramente navegada no grão mais baixo, ou pai compartilhado por múltiplas fatos em grãos diferentes.
- **Anti-padrão clássico**: 1 tabela larga tipo Excel — derrota a compressão do VertiPaq em atributo de dimensão repetido e impede medida reutilizável.
- **Grão único e documentado por fato.** Ex.: "1 linha por item de pedido por dia". Misturar grão quebra agregação e duplica contagem.
- **Dimensão descreve (filtra/agrupa); fato mede (soma/conta).** Nunca misturar as duas numa tabela.
- **Chave surrogate**: inteiro no lado "1" de todo relacionamento. Se a fonte não tem, adiciona índice no Power Query. String/GUID como chave prejudica compressão e velocidade de join.
- **Dimensão role-playing** (`Data Pedido`, `Data Envio`, `Data Entrega`): preferir **tabelas separadas** (uma por papel) em vez de 1 dimensão com múltiplos relacionamentos inativos — permite filtrar por papéis diferentes simultaneamente, sem precisar `USERELATIONSHIP` em toda medida. Renomear coluna por papel (`Ano Envio`, não `Ano`).
- **Dimensão junk**: combinar várias flags de baixa cardinalidade (status, gênero, faixa etária) numa dimensão via produto cartesiano + chave surrogate — reduz ruído e tamanho.
- **Dimensão degenerada**: manter identificador de baixa cardinalidade usado só pra filtro (ex.: número do pedido) direto na fato — não criar tabela separada pra 1 coluna só.
- **Muitos-para-muitos entre dimensões**: bridge table factless, nunca filtro bidirecional.
- **Dimensão conformada**: reutilizar a mesma definição de cliente/produto/data entre fatos que precisam ser comparáveis; se cada fato usa uma versão diferente, documentar a semântica e não apresentar o cruzamento como equivalente.
- **Histórico**: definir onde uma alteração de atributo será tratada. SCD tipo 1 sobrescreve e tipo 2 preserva histórico; a decisão pertence preferencialmente à camada upstream e deve ser compatível com o grão da fato.

## Anti-padrões — recusar

- Tabela única flat, sem dimensão.
- Snowflake copiado verbatim do schema OLTP de origem.
- Coluna calculada fazendo trabalho de Power Query (limpeza de string, fix de tipo, merge).
- Importar toda coluna "por via das dúvidas".
- Múltiplas tabelas Date físicas pro mesmo papel em vez de role-playing duplicado.
- Não esconder nada — expor chave surrogate e coluna raw-source pro usuário final.

## Entrada

Objetivo, contexto do cliente, ambiente, grão de cada fato, fontes disponíveis, artefatos autorizados, restrições e critérios de aceite.

## Saída

Diagrama/definição de tabelas fato e dimensão com grão documentado, chaves surrogate identificadas, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em desenho de esquema (fato/dimensão/grão/chave). Não criar relacionamento (`create-relationships`), não criar medida (`create-dax-measures`), não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

Microsoft Learn — [Understand star schema and the importance for Power BI](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema), *Composite model guidance*. SQLBI — *Optimizing High Cardinality Columns in VertiPaq*, *Data Import Best Practices*.
