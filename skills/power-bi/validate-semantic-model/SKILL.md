---
name: validate-semantic-model
description: Valida modelo semântico antes de promover — checklist de grão/relacionamento/DAX/RLS-OLS, BPA, teste de RLS com identidade real. Use quando a demanda envolver revisar, aprovar ou dar sign-off num modelo Power BI/Fabric antes de subir de ambiente.
---

# Validate Semantic Model

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de validar.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Rodar o checklist abaixo, na ordem — item que falha bloqueia promoção, corrige antes de seguir (issue compõe rio abaixo).
4. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
5. Bloquear destruição ou produção até aprovação humana.
6. Encaminhar itens fora do escopo por handoff.
7. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Checklist de validação

1. **Grão**: cada fato tem grão único documentado em português simples? Grão misto quebra agregação.
2. **Esquema**: é estrela? Dimensão desnormalizada? Existe Date table marcada, Auto Date/Time desligado?
3. **Relacionamento**: todos 1:many, sentido único por default? Flag bidirecional tem justificativa escrita?
4. **Storage mode**: Import por default? DirectQuery/Dual/composto só com justificativa (volume, freshness, governança)?
5. **DAX**: coluna calculada fazendo trabalho de medida (`IF` sobre divisão em vez de `DIVIDE`, `EARLIER` em vez de `VAR`, `FILTER(tabela,...)` onde filtro booleano resolveria), VAR faltando em sub-expressão repetida.
6. **RLS/OLS**: role dinâmica testada com identidade **externa real**, não a do autor. RLS testada só pelo autor com "View as roles" é falha de governança top-3.
7. **BPA**: Tabular Editor Best Practice Analyzer limpo — descrição faltando, chave exposta, format string ausente.
8. **Reprodução**: resultado de medidas críticas comparado contra um recorte de fonte ou cálculo manual, com filtros, data de execução e tolerância registrados.

Se qualquer item falhar, corrigir antes de seguir — problema composto rio abaixo (relatório, medida dependente, RLS) custa mais caro depois.

## RLS — teste correto

`Test as role` é útil para validar filtros de role, mas expressões dinâmicas usam a identidade do autor. Bug de matching de UPN para usuário externo/convidado só aparece com conta externa real; testar no serviço com essa identidade e registrar o UPN efetivamente retornado. Para DirectQuery com SSO, `Test as role` tem limitações e a validação deve ocorrer como Viewer real. Combinar OLS com RLS pra coluna sensível (salário, CPF): RLS filtra linha, OLS esconde coluna/tabela inteira — defesa em profundidade. RLS só se aplica a Viewer; Admin/Member/Contributor do workspace ignoram RLS — nunca assumir papel de workspace como fronteira de segurança de dado.

## Anti-padrões — bloquear promoção

- Medida implícita (arrastar coluna pro value well) em vez de medida DAX explícita.
- `IF([Den]=0, BLANK(), [Num]/[Den])` em vez de `DIVIDE`.
- RLS testada só pelo autor.
- Modelo e relatório na mesma workspace com a mesma lista de Contributor.
- Agendamento de refresh setado em Dev e esperado que "deploie" pra Prod — não deploia, precisa reconfigurar no alvo.

## Entrada

Objetivo, contexto do cliente, ambiente, modelo/artefato a validar, artefatos autorizados, restrições e critérios de aceite.

## Saída

Relatório de validação (item por item do checklist, pass/fail), lista de bloqueios com correção proposta, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em validação — não corrige modelo diretamente (encaminha pra `create-dax-measures`/`create-relationships`/`design-star-schema` conforme o achado), não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

Microsoft Learn — [RLS with Power BI](https://learn.microsoft.com/mt-mt/fabric/security/service-admin-row-level-security), *Design guidance for date tables*. Tabular Editor blog — *RLS in semantic models*, *7 mistakes for experts*. SQLBI — *Bidirectional relationships and ambiguity in DAX*, `DIVIDE`.
