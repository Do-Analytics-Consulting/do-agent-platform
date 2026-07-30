---
name: secrets-management
description: Aplica Secrets Management na Do Analytics. Use quando a demanda envolver secrets management, sua revisão ou evidências.
---

# Secrets Management

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Secrets Management.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Usar variável/secret store; nunca Git, log ou evidência.
7. Definir rotação, escopo, expiração, auditoria e revogação.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Secrets Management. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
