---
name: document-fabric-project
description: Criar e revisar documentação operacional e arquitetural de projetos Microsoft Fabric, cobrindo objetivos, itens, contratos de dados, lineage, dependências, segurança, ambientes, CI/CD, observabilidade, SLA, runbooks e decisões. Usar para handoff, auditoria e prontidão operacional. Não usar para documentar segredo nem afirmar estado não verificado.
---

# Document Fabric Project

## Fluxo obrigatório

1. Confirmar cliente, repositório, ambiente, versão, público, itens e critérios de aceite.
2. Descobrir estado atual autorizado e separar fato observado, inferência, decisão e premissa.
3. Aplicar o contrato em [references/documentation-contract.md](references/documentation-contract.md) proporcionalmente ao risco.
4. Representar fontes, dependências, identidades, conexões, destinos, consumidores e ownership.
5. Registrar operação: agenda, SLA, qualidade, monitoramento, incidentes, replay, rollback e recuperação.
6. Validar links, nomes, ambientes, owners e versão contra artefatos reais.
7. Publicar somente no path isolado e autorizado; registrar lacunas e próxima revisão.

## Regras

- Documentação descreve o estado verificável, não o desejado sem rótulo.
- Não copiar token, segredo, string de conexão ou amostra sensível.
- Não usar screenshot como única fonte de verdade quando houver artefato versionável.
- Atualizar documento junto da mudança e vincular evidência/decisão.
- Runbook deve ser acionável por alguém que não participou da implementação.

## Saída mínima

Resumo, escopo, arquitetura, inventário, contratos, lineage, segurança, ambientes, entrega, operação, validação, riscos, premissas, decisões, handoffs e histórico de revisão.

## Entrada

Objetivo, contexto do cliente, ambiente, escopo documental autorizado, itens Fabric, fontes de evidência, público-alvo e critérios de aceite.

## Saída

Inventário e documentação versionável, testes de consistência, evidências de cobertura e origem, riscos, premissas, decisões e handoffs.

## Limites

Encaminhar descoberta técnica à skill proprietária. Não alterar artefato para fazê-lo coincidir com a documentação nem inventar owner/SLA ausente.

## Fontes

- Microsoft Learn: [Data lifecycle in Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/data-lifecycle)
- Microsoft Learn: [Fabric security documentation](https://learn.microsoft.com/en-us/fabric/security/)
