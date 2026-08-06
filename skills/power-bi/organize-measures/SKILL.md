---
name: organize-measures
description: Organiza medidas numa tabela Measures dedicada com Display Folders por tema. Use quando a demanda envolver arrumar/mover medida espalhada em tabela fato, ou estruturar pasta de exibição do modelo.
---

# Organize Measures

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de reorganizar.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Mover toda medida pra tabela Measures dedicada (nunca deixar medida "morando" na tabela fato/dimensão).
4. Agrupar por Display Folder temático; usar `/` pra sub-pasta aninhada.
5. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
6. Bloquear destruição ou produção até aprovação humana.
7. Encaminhar itens fora do escopo por handoff (lógica/nome da medida → `create-dax-measures`/`power-bi-dax-standard`).
8. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Padrão

- **1 tabela Measures vazia**, oculta depois que as medidas estão dentro — não deixa medida presa em tabela fato/dimensão (mistura estrutura de dado com lógica de negócio, dificulta achar a medida).
- **Display Folder por assunto**: `Sales\YTD`, `Sales\YoY`, `Sales\Ratios` — agrupa medida relacionada, evita lista plana de 50+ medidas no field list.
- `/` no nome do Display Folder cria grupo aninhado automaticamente no field list.
- Mover medida de tabela é operação distinta de trocar sua pasta — tratar como 2 ações separadas, não confundir "onde a medida mora" com "como ela aparece agrupada".

## Entrada

Lista de medidas e localização atual (tabela onde estão hoje), taxonomia de pastas desejada, artefatos autorizados, restrições e critérios de aceite.

## Saída

Medidas movidas pra tabela Measures, organizadas em Display Folder, teste confirmando que nada quebrou (medida dependente de medida movida continua resolvendo), documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em mover/organizar — não altera lógica DAX (`create-dax-measures`) nem nome (`power-bi-dax-standard`). Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

SQLBI (Russo & Ferrari) — *The Definitive Guide to DAX*, Measures table e Display Folders. Microsoft Learn — DAX best practices.
