---
name: validate-fabric-project
description: Aplica Validate Fabric Project na Do Analytics. Use quando a demanda envolver validate fabric project, sua revisão ou evidências.
---

# Validate Fabric Project

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Validate Fabric Project.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.

## Checklist de validação

1. Contexto, ambiente, item, owner e critério de aceite estão identificados.
2. Schema, tipos, chaves, contagens e regras de qualidade foram testados em amostra e execução representativa.
3. Dependências, parâmetros, conexões e permissões efetivas pertencem ao ambiente correto.
4. Pipeline/notebook/Dataflow é observável, reexecutável e produz evidência de falha acionável.
5. Dados sensíveis, OneLake access, SQL/semantic-model security e grupos foram revisados quando aplicável.
6. Há smoke test pós-deploy, rollback e aprovação humana antes de PROD.

Falha em item bloqueante interrompe a promoção e gera handoff para a skill de correção; esta skill não corrige silenciosamente.

## Fontes

Microsoft Learn — [Fabric security](https://learn.microsoft.com/en-us/fabric/security/security-overview), [CI/CD network security](https://learn.microsoft.com/en-us/fabric/cicd/cicd-security).

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Validate Fabric Project. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
