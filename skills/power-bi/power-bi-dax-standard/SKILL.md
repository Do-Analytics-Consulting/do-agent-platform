---
name: power-bi-dax-standard
description: Padrão de código DAX da Do Analytics — nomenclatura de medida, format string, formatação de VAR/CALCULATE, checklist de code review. Use quando a demanda envolver revisar estilo/padrão de medida DAX já escrita (não criar do zero — isso é create-dax-measures).
---

# Power BI DAX Standard

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de revisar o padrão.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Revisar contra o checklist de estilo abaixo; medida explícita, nome de negócio, VAR, `DIVIDE`, contexto/total/performance validados.
4. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
5. Bloquear destruição ou produção até aprovação humana.
6. Encaminhar itens fora do escopo por handoff (lógica da medida em si → `create-dax-measures`; organização em pasta → `organize-measures`).
7. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Padrão de nomenclatura

- Nome de medida: Title Case, palavra completa, sem prefixo húngaro. `Sales YTD`, `Sales YoY %` — não `mSlsYTD`.
- Vocabulário consistente: `Total <X>`, `<X> YTD`, `<X> LY`, `<X> % of Total`, `<X> Rank`.
- Sempre qualificar coluna com a tabela (`'Table'[Column]`); nunca qualificar medida com tabela (`[Measure]`, não `'Table'[Measure]`) — contrato visual que deixa medida e coluna reconhecíveis à primeira vista.

## Padrão de formatação de código

- 1 statement por linha em `VAR`/`RETURN`; indentar argumento de filtro do `CALCULATE`.
- Comentar o *porquê*, não o *o quê* — o código já diz o que faz.
- **Format String sempre na medida**, nunca no visual. Moeda/percentual/decimal pertencem à métrica, não à tela que a exibe.

| Tipo | Format string |
|---|---|
| Moeda | `"$#,0;-$#,0;$0"` |
| Percentual | `"0.0%;-0.0%;0%"` |
| Inteiro | `"#,0;-#,0;0"` |
| Data | `"dd-mmm-yyyy"` |

## Checklist de code review

- [ ] Medida explícita (nunca implícita, arrastar coluna).
- [ ] `DIVIDE` em vez de `IF(den=0, BLANK(), num/den)`.
- [ ] `VAR` abrindo toda medida não-trivial, sub-expressão repetida calculada 1x só.
- [ ] Sem `EARLIER` (substituir por `VAR`).
- [ ] Sem `IFERROR` engolindo erro (corrigir causa raiz).
- [ ] Filtro booleano em `CALCULATE` em vez de `FILTER(tabela, condição)` quando dá.
- [ ] Format String setado, Data Category quando aplicável.
- [ ] Nome segue vocabulário padrão, sem prefixo húngaro.

Detalhe técnico de cada regra (por que `DIVIDE`, por que `VAR`) fica em `create-dax-measures` — aqui é o checklist de conformidade, não a explicação.

## Entrada

Medida(s) DAX já escrita(s), contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Relatório de conformidade (checklist item por item), lista de não-conformidade com correção sugerida, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em padrão/estilo de código DAX já existente — não escreve medida nova (`create-dax-measures`), não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

SQLBI (Russo & Ferrari) — *The Definitive Guide to DAX*, convenção de nomenclatura e formatação. Microsoft Learn — DAX best practices.
