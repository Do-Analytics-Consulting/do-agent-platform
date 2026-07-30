---
name: do-architecture
description: Aplica Do Architecture na Do Analytics. Use quando a demanda envolver do architecture, sua revisão ou evidências.
---

# Do Architecture

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Do Architecture.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Separar camadas e responsabilidades.
7. Registrar ADRs com alternativas e consequências.
8. Cobrir isolamento, segurança, observabilidade, escala, recuperação, continuidade e integração.
9. Escolher batch/streaming e padrões medalhão, lakehouse, DW ou aplicação.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Do Architecture. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
