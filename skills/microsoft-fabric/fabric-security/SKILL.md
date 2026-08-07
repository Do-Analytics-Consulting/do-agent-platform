---
name: fabric-security
description: Aplica Fabric Security na Do Analytics. Use quando a demanda envolver fabric security, sua revisão ou evidências.
---

# Fabric Security

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Security.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Modelar separadamente papéis de workspace, permissões de item, OneLake e compute; revisar acesso efetivo antes de conceder ou promover.

## Controles essenciais

- Aplicar menor privilégio por grupo do Entra ID, com owner definido e revisão periódica; evitar contas individuais e credenciais compartilhadas.
- Workspace não substitui controle de dado: aplicar OneLake security em tabela/pasta e permissões de SQL/semantic model quando o consumidor acessa por compute.
- Tratar segredos como configuração de ambiente; não versionar, registrar em log ou propagar para outro ambiente.
- Avaliar efeitos de private endpoints, outbound access protection e deployment pipelines antes de habilitá-los: há combinações não suportadas.

## Fontes

Microsoft Learn — [Security in Fabric](https://learn.microsoft.com/en-us/fabric/security/security-overview), [OneLake security roles](https://learn.microsoft.com/en-us/fabric/onelake/security/create-manage-roles), [CI/CD network security](https://learn.microsoft.com/en-us/fabric/cicd/cicd-security).

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Security. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
