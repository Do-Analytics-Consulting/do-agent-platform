---
name: power-bi-modeling
description: Edita o modelo tabular — tabelas, colunas, medidas, relacionamentos, RLS, calculation group, hierarquia, partição. Use quando a demanda envolver editar semantic model contra Desktop, Fabric ou pasta PBIP.
---

# Power BI Modeling

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Power BI Modeling.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Atuar somente em tabelas, colunas, relacionamentos, hierarquias, medidas, TMDL, DAX, formatação, pastas e documentação.
7. Não alterar páginas, visuais, temas, bookmarks ou backgrounds — camada de relatório é PBIR, fora do escopo semântico.

## Calculation group

Substitui família de medida repetitiva (YTD/MTD/QTD/PY de toda métrica) por 1 conjunto de itens de cálculo aplicado sobre a medida selecionada — evita explosão combinatória (métrica × período = N×M medidas físicas). Precedência entre múltiplos grupos é ordenada; grupo de maior precedência aplica por último.

Antes de introduzir calculation group, listar medidas que não devem ser transformadas (por exemplo, percentuais ou medidas de status), definir precedência com grupos existentes e testar format string dinâmica. Não introduzir grupo só para reduzir a contagem de objetos se ele tornar o modelo menos compreensível ao consumidor.

## Hierarquia de usuário

Agrupa colunas relacionadas numa navegação drill-down no field list (`Ano → Trimestre → Mês → Dia`) sem criar relacionamento novo — metadado de apresentação sobre colunas que já existem na mesma tabela. Diferente de Display Folder: hierarquia é navegação estruturada com ordem fixa; Display Folder é só agrupamento visual.

## Partição

Divide a fatia física de dado de uma tabela (por período, por fonte) — permite storage mode diferente por partição e refresh incremental (atualiza só a partição nova). Ver `optimize-semantic-model` pra critério de quando usar.

## Gotchas gerais de edição de modelo

- Coluna/tabela calculada não materializa na criação — precisa de refresh (`Calculate` ou `Full`) antes de qualquer medida contra ela funcionar.
- Chave de linha em tabela modo Import é gerenciada pelo engine automaticamente — só DirectQuery aceita chave explícita.
- Renomear tabela preserva o binding de origem — só o nome do objeto no modelo muda.

## Plano seguro de alteração

1. Inventariar objetos dependentes: medidas, relações, roles, hierarquias, perspectivas e relatórios consumidores.
2. Verificar compatibilidade do destino (Desktop, PBIP/TMDL ou serviço) antes de usar recursos como Direct Lake, calculation groups ou partições.
3. Fazer mudança pequena e reversível, salvar, executar refresh apropriado e validar DAX de controle.
4. Comparar resultado com o baseline e registrar impacto, rollback e pendências de ambiente.

## Entrada

Objetivo, contexto do cliente, ambiente, conexão alvo (Desktop/Fabric/PBIP), artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Power BI Modeling. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

[TMDL language reference](https://learn.microsoft.com/en-us/analysis-services/tmdl/tmdl-overview) — sintaxe de calculation group, hierarquia e partição. Microsoft Skills for Fabric — [semantic-model-authoring](https://github.com/microsoft/skills-for-fabric/tree/main/skills/semantic-model-authoring) (fluxo de inventário, alteração e validação).
