---
name: fabric-cicd
description: Projetar e revisar CI/CD para itens Microsoft Fabric usando Git, PRs, deployment pipelines ou automação autorizada, com suporte por tipo de item, dependências, configuração por ambiente, validação, promoção e rollback. Usar para source control, deploy e troubleshooting de sincronização. Não usar para publicar PROD sem aprovação nem presumir que todo item ou propriedade é promovido.
---

# Fabric CI/CD

## Fluxo obrigatório

1. Confirmar repo/branch, cliente, ambientes, workspaces, item types, owners, aprovação e estratégia de promoção.
2. Inventariar definições, dependências e propriedades externas; verificar suporte vigente por item antes de escolher Git ou deployment pipeline.
3. Separar conteúdo versionável de conexão, identidade, segredo, schedule, permissão e configuração de ambiente.
4. Definir ordem de entrega e bindings com [references/deployment-patterns.md](references/deployment-patterns.md).
5. Validar diff e conflitos antes de sincronizar; impedir overwrite de mudança remota não incorporada.
6. Promover primeiro em ambiente não produtivo, resolver configuração e executar validação/smoke test.
7. Preparar rollback compatível com o tipo de mudança e registrar limitações não automatizadas.
8. Para PROD, exigir PR aprovado, artefato imutável, evidência e aprovação humana separada.

## Regras

- Git não é backup de estado externo nem prova de deploy concluído.
- Não assumir que dependência, binding, schedule, permissão ou conexão acompanha a definição.
- Não armazenar segredo nem identificador rígido de outro ambiente.
- Não resolver conflito selecionando um lado sem entender a origem e o impacto.
- Não combinar mudança de plataforma externa no mesmo fluxo sem handoff e ownership.

## Evidência mínima

Commit/artefato, diff, matriz de suporte, dependências, configuração resolvida, resultado de sync/deploy, smoke test, itens manuais, risco, rollback e aprovação.

## Entrada

Objetivo, contexto do cliente, ambiente de origem e destino, repositório/branch autorizados, artefatos, dependências, parâmetros por ambiente, aprovações e critérios de aceite.

## Saída

Plano ou configuração de CI/CD versionável, testes de promoção e smoke tests, documentação, evidências de deploy, riscos, premissas, decisões e handoffs.

## Limites

Encaminhar pipeline CI externo ao especialista de plataforma. Proteções de rede e identidade exigem segurança. Esta skill não faz merge, push ou deploy fora da autorização explícita.

## Fontes

- Microsoft Learn: [CI/CD for Data Factory pipelines](https://learn.microsoft.com/en-us/fabric/data-factory/cicd-pipelines)
- Microsoft Learn: [CI/CD network security](https://learn.microsoft.com/en-us/fabric/cicd/cicd-security)
