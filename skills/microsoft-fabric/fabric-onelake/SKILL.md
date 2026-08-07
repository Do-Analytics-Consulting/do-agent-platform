---
name: fabric-onelake
description: Aplica Fabric Onelake na Do Analytics. Use quando a demanda envolver fabric onelake, sua revisão ou evidências.
---

# Fabric Onelake

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Onelake.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Inventariar origem, destino, tipo de acesso, proprietário e impacto de cada shortcut antes de criá-lo.

## Padrão OneLake

- OneLake é o lago lógico compartilhado da organização; organizar dados por domínio/produto e evitar criar cópias para contornar ownership.
- Shortcut referencia dado sem copiá-lo; acesso continua sendo aplicado na origem. Confirmar permissões, disponibilidade e responsabilidade do produtor antes de depender dele.
- Separar permissão de workspace, permissão de item, acesso OneLake e permissão de compute. Uma delas não implica as demais.
- Documentar caminho, finalidade, origem, consumidor e plano de contingência para atalhos críticos.

## Fontes

Microsoft Learn — [OneLake documentation](https://learn.microsoft.com/en-us/fabric/onelake/), [Fabric permission model](https://learn.microsoft.com/en-us/fabric/security/permission-model).

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Onelake. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
