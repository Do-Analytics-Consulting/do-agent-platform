---
name: power-bi-tmdl-standard
description: Padrão de arquivo TMDL/PBIP em Git — encoding, .gitignore, diff limpo, ciclo Desktop-Git-Deploy. Use quando a demanda envolver versionar PBIP, revisar PR de TMDL, ou decidir PBIP vs PBIX como fonte da verdade.
---

# Power BI TMDL Standard

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de aplicar o padrão.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Produzir TMDL determinístico e revisar diff pra não alterar objeto de relatório sem querer.
4. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
5. Bloquear destruição ou produção até aprovação humana.
6. Encaminhar itens fora do escopo por handoff.
7. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Padrão de arquivo

- **PBIP é a fonte da verdade, nunca PBIX.** PBIX é blob binário; PBIP é pasta de texto (`.SemanticModel` em TMDL, `.Report` em PBIR JSON, mais o ponteiro `.pbip`) — diff limpo, merge possível, edição programática.
- **Commitar o `.gitignore` que o Desktop gera** (exclui `cache.abf`, `localSettings.json`) — não regenerar do zero.
- **UTF-8 sem BOM** ao editar TMDL fora do Desktop; configurar `autocrlf` no Git (Desktop grava CRLF).
- Rodar **Tabular Editor Best Practice Analyzer como gate de CI** no TMDL — pega descrição faltando, chave escondida violada, DAX ineficiente, format string ausente, antes de chegar em prod.

## Ciclo de vida

Feature branch → PR (revisão de diff TMDL) → merge main → sync workspace Dev → promove via Deployment Pipeline. **Nunca editar modelo direto no workspace Prod** — edição nasce no Desktop contra o repo PBIP, entra no Dev, sobe pelo pipeline. Edição direta em serviço passa por cima da revisão, quebra o sync com Git, e é sobrescrita no próximo deploy.

PBIP/PBIR evoluem com o Power BI Desktop. Fixar a versão/schema usado pelo projeto, abrir uma cópia de teste na versão-alvo e registrar o procedimento de rollback antes de conversão ampla. Alterar TMDL fora do Desktop exige reabrir o projeto para recarregar a definição; nunca manter Desktop aberto como escritor concorrente.

## Roundtrip TMDL

Exportar modelo pra pasta TMDL → editar/revisar texto no editor → reimportar. Usar esse roundtrip pra qualquer edição em lote que seria tediosa objeto por objeto.

## Revisão de diff — o que checar

- Diff toca só `.SemanticModel/` quando a mudança era só de modelo — se `.Report/` mudou sem intenção, algo vazou da camada de relatório.
- Objeto renomeado aparece como rename limpo no diff, não delete+create (perde histórico/lineage tag).
- `lineageTag` não deveria mudar em edição que não é criação nova.
- A estrutura continuou abrível e a validação de TMDL/PBIR disponível no ambiente passou antes de solicitar revisão.

## Entrada

Repo PBIP, branch/PR a revisar, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

TMDL determinístico e revisado, resultado do BPA, diff limpo (sem contaminação de `.Report/`), testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em padrão de arquivo/diff TMDL — não edita conteúdo semântico em si (`power-bi-modeling`/`create-dax-measures`). Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

Microsoft Learn — [Power BI Desktop project report folder](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report), [TMDL view](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tmdl-view), *Fabric deployment pipelines process*, *Deploy PBIP using fabric-cicd*. Tabular Editor blog — *XMLA endpoint*.
