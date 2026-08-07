---
name: fabric-cicd
description: Aplica Fabric Cicd na Do Analytics. Use quando a demanda envolver fabric cicd, sua revisão ou evidências.
---

# Fabric Cicd

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Cicd.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Validar suporte do item, dependências e regras de deploy no ambiente de destino antes de promover.

## Entrega controlada

- Usar Git e PR como fonte revisável do artefato; manter conexões, segredos, agenda e permissões como configuração de ambiente.
- Promover em ordem de dependência: infraestrutura/conexões autorizadas, dados, transformações e itens consumidores. Registrar quaisquer bindings que não sejam promovidos automaticamente.
- Validar artefato no destino com teste de smoke, evidência de execução e plano de rollback antes de aprovação humana para PROD.
- Não supor compatibilidade entre Git integration, deployment pipeline e proteções de rede; consultar suporte atual antes de desenhar o fluxo.

## Fontes

Microsoft Learn — [CI/CD network security](https://learn.microsoft.com/en-us/fabric/cicd/cicd-security), *Fabric Git integration* e *Deployment pipelines*.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Cicd. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
