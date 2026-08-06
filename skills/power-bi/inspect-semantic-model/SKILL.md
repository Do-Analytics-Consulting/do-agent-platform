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

## Ferramentas de inspeção

- **DAX Studio + Server Timings**: separa tempo em Formula Engine (FE) vs Storage Engine (SE) por query. FE alto = DAX ruim; SE alto = modelo/volume ruim.
- **VertiPaq Analyzer**: tamanho por coluna, cardinalidade, overhead de dicionário — mostra exatamente qual coluna infla o modelo.
- **Performance Analyzer** (Desktop): tempo de render por visual na camada de relatório — mira em visual >1s.
- Meta prática: focar tempo de investigação em visual/medida onde tempo DAX > 500ms.

## O que reportar (não corrigir aqui)

- Colunas de maior cardinalidade/tamanho (candidatas a split, remoção, mudança de tipo).
- Medidas com FE alto (candidatas a revisão de `create-dax-measures`).
- Tabelas/colunas importadas e nunca referenciadas em medida/relacionamento/visual.
- Relacionamento bidirecional ou inativo em uso.

## Entrada

Modelo/artefato a inspecionar, sintoma relatado ("lento", "grande", "refresh demorado"), contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Relatório de diagnóstico (métrica + causa provável, sem aplicar fix), lista priorizada de achados pra `optimize-semantic-model`, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em inspeção read-only — não altera o modelo (isso é `optimize-semantic-model`/`create-dax-measures`). Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

DAX Studio docs — Server Timings e VertiPaq Analyzer. SQLBI — *Optimizing High Cardinality Columns in VertiPaq*.
