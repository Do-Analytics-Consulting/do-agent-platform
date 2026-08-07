---
name: inspect-semantic-model
description: Inspeciona modelo semântico read-only — tamanho, cardinalidade, contagem de linha, tempo de query. Diagnóstico, não correção (isso é optimize-semantic-model). Use quando a demanda for "por que esse modelo é grande/lento", sem ainda saber a causa.
---

# Inspect Semantic Model

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de inspecionar.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Coletar métrica via ferramenta read-only abaixo — não alterar nada nessa etapa.
4. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
5. Bloquear destruição ou produção até aprovação humana.
6. Encaminhar itens fora do escopo por handoff (correção do achado → `optimize-semantic-model`).
7. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Evidência de inspeção

- Usar somente a capacidade read-only autorizada ao agente para coletar metadados, cardinalidade, contagem de linhas, armazenamento e métricas de consulta disponíveis.
- Quando houver tempos por motor de consulta, tratá-los como hipóteses de diagnóstico, não vereditos: correlacionar com filtros, cache, cardinalidade e a medida ou visual que disparou a consulta.
- Separar latência de consulta, renderização, refresh, gateway/rede e pressão de capacidade. Se a capacidade autorizada não expuser uma métrica, declarar a limitação em vez de inferir a causa.
- Priorizar um sintoma reproduzível, com consulta/filtros, horário e baseline registrados, antes de recomendar correção.

## O que reportar (não corrigir aqui)

- Colunas de maior cardinalidade/tamanho (candidatas a split, remoção, mudança de tipo).
- Medidas ou consultas com tempo de cálculo alto (candidatas a revisão de `create-dax-measures`).
- Tabelas/colunas importadas e nunca referenciadas em medida/relacionamento/visual.
- Relacionamento bidirecional ou inativo em uso.

## Entrada

Modelo/artefato a inspecionar, sintoma relatado ("lento", "grande", "refresh demorado"), contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Relatório de diagnóstico (métrica + causa provável, sem aplicar fix), lista priorizada de achados pra `optimize-semantic-model`, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em inspeção read-only — não altera o modelo (isso é `optimize-semantic-model`/`create-dax-measures`). Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

Microsoft Learn — [Optimization guide for Power BI](https://learn.microsoft.com/en-us/power-bi/guidance/power-bi-optimization), [Monitor report performance](https://learn.microsoft.com/en-us/power-bi/guidance/monitor-report-performance). SQLBI — *Optimizing High Cardinality Columns in VertiPaq*.
