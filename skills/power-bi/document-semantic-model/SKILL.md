---
name: document-semantic-model
description: Documenta grão, descrição de medida/tabela, linhagem e matriz de teste RLS de um modelo semântico. Use quando a demanda envolver escrever/atualizar documentação de modelo Power BI/Fabric antes de promover ou entregar pro cliente.
---

# Document Semantic Model

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de documentar.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Documentar seguindo os 5 itens obrigatórios abaixo — nenhum é opcional pra workspace governado.
4. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
5. Bloquear destruição ou produção até aprovação humana.
6. Encaminhar itens fora do escopo por handoff.
7. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## O que todo workspace governado precisa ter documentado

1. **README** no repo descrevendo grão do modelo e cadência de refresh.
2. **Descrição de medida** no próprio TMDL (`description` no `measure_operations`) — cobrado pelo Best Practice Analyzer, não é opcional.
3. **Diagrama de linhagem** ou link pro Purview (Lineage View / Impact Analysis) — antes de deletar/alterar um modelo, precisa ver todo relatório/app/dataflow downstream.
4. **Matriz de teste RLS**: papel × usuário-exemplo × contagem de linha esperada.
5. **Runbook de triagem de falha de refresh**.

Para cada item, registrar owner de negócio/técnico, origem, data de revisão e critério de atualização. Linhagem não substitui contrato: documentar grão, definição de métrica, origem, transformações relevantes e limitações conhecidas para que um consumidor consiga avaliar adequação do dado.

## Onde a descrição vive

- Descrição de tabela/coluna/medida vive no próprio objeto do modelo, exporta pra TMDL, fica versionada com o resto do modelo — não é comentário à parte, se perde em refactor.
- Modelo multi-idioma precisa de tradução por cultura de `Caption`/`Description`/`DisplayFolder`, não só do idioma default.

## Entrada

Modelo/artefato a documentar, grão de cada fato, cadência de refresh, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

README com grão e cadência, descrição preenchida em medida/tabela/coluna crítica, matriz de teste RLS, runbook de triagem, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em documentação — não altera lógica do modelo (`create-dax-measures`/`create-relationships`), não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

Microsoft Learn — *Tenant-level auditing*, *Semantic models across workspaces*, [RLS](https://learn.microsoft.com/mt-mt/fabric/security/service-admin-row-level-security). Tabular Editor blog — *7 mistakes for experts* (descrição/BPA).
