---
name: sql-server
description: Aplica SQL Server na Do Analytics. Use quando a demanda envolver sql server, sua revisão ou evidências.
---

# SQL Server

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de SQL Server.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Escolher clustered index e avaliar nonclustered, filtered e INCLUDE.
7. Validar planos reais, estatísticas, locks e transaction log.
8. Não transportar regras de outras engines.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em SQL Server. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
