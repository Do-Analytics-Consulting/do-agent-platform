---
name: fabric-architecture
description: Projetar e revisar arquiteturas Microsoft Fabric para engenharia de dados, escolhendo entre Lakehouse, Warehouse, Dataflow Gen2, Copy job, pipelines, notebooks, OneLake e modelos semânticos. Usar para decisões de topologia, workspaces, fluxo ponta a ponta, responsabilidades, capacidade, segurança, custo, recuperação e trade-offs. Não usar para implementar DAX, relatórios Power BI, workloads de Real-Time Intelligence ou migrações especializadas.
---

# Fabric Architecture

## Fluxo obrigatório

1. Confirmar o contexto de cliente e ambiente propagado pelo agente, os critérios de aceite e as capacidades autorizadas. Bloquear em caso de ausência ou divergência.
2. Inventariar fontes, consumidores, volumes, frequência, latência, classificação, região, identidades, SLA/RPO/RTO e restrições de custo.
3. Desenhar o fluxo origem → ingestão → armazenamento → transformação → serving → consumo, atribuindo owner e contrato a cada fronteira.
4. Escolher os itens por necessidade, usando a matriz em [references/decision-matrix.md](references/decision-matrix.md); não começar pela preferência de ferramenta.
5. Definir topologia de workspaces e domínios, isolamento DEV/HML/PROD, ownership, conexões e promoção.
6. Verificar segurança efetiva, capacidade, observabilidade, retenção, recuperação e impacto de falha antes de recomendar implementação.
7. Entregar diagrama textual, ADRs, riscos, premissas, plano de validação e handoffs. Não implementar detalhes de outra especialidade.

## Regras de decisão

- Preferir OneLake e formatos abertos; justificar cópia, duplicação ou exportação.
- Usar Lakehouse para Delta/Spark e engenharia; Warehouse para serving SQL governado; modelo semântico para métricas analíticas.
- Separar autoria, consumo e operação quando exigirem permissões ou evidências diferentes.
- Tratar workspace como fronteira de colaboração, não como substituto de segurança no dado.
- Não fixar IDs, endpoints, capacidades ou credenciais. Descobrir o estado pelo recurso autorizado e confirmar antes de escrever.
- Tornar reexecução, rollback e observabilidade propriedades da arquitetura, não tarefas posteriores.

## Evidência mínima

- Inventário de entradas e dependências.
- Decisões e alternativas rejeitadas com motivo.
- Fluxo de dados, confiança e ownership.
- Matriz de ambiente, identidade e acesso.
- Estimativa de volume/capacidade e riscos operacionais.
- Critérios de teste, promoção, rollback e recuperação.

## Entrada

Objetivo, contexto do cliente, ambiente, requisitos funcionais e não funcionais, fontes, consumidores, restrições, volumes, SLA/SLO e critérios de aceite.

## Saída

Arquitetura e decisões versionáveis, testes ou validações de viabilidade, documentação e diagramas, evidências, riscos, premissas e handoffs.

## Limites e handoff

Encaminhar DAX/modelo semântico ao especialista Power BI; provisioning/CI externo ao especialista de plataforma; privacidade regulatória ao responsável de segurança; migração de plataforma ao agente correspondente. Nunca acessar PROD, ampliar permissão, revelar segredo ou substituir aprovação humana.

## Fontes

- Microsoft Learn: [Data lifecycle in Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/data-lifecycle)
- Microsoft Learn: [Fabric decision guide](https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-pipeline-dataflow-spark)
- Microsoft Learn: [Fabric security overview](https://learn.microsoft.com/en-us/fabric/security/security-overview)
