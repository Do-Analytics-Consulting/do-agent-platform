# Contrato de documentação Fabric

## Estrutura

1. Objetivo, escopo, público, cliente, ambiente e versão.
2. Arquitetura e decisões com alternativas.
3. Inventário de workspaces, itens, owners e criticidade.
4. Fontes, destinos, contratos de dados e classificação.
5. Lineage e dependências de execução/deploy.
6. Identidades, conexões e modelo de acesso sem segredos.
7. Parâmetros, schedules e configuração por ambiente.
8. Qualidade, observabilidade, SLA/SLO e alertas.
9. Runbook de falha, replay, rollback, acesso e incidente.
10. Riscos, premissas, limitações, handoffs e revisão.

## Inventário mínimo por item

Nome e tipo, workspace/ambiente, propósito, owner, fonte/destino, consumidores, identidade de execução, frequência, SLA, retenção, classificação, dependências, Git/deploy, monitoramento e estado.

## Lineage

Mostrar fluxo e transformação entre origem e consumidor. Diferenciar lineage observado pelo serviço de dependência lógica documentada. Incluir conexões e propriedades que não são promovidas automaticamente.

## Runbook

Para cada falha relevante: sintoma, primeira evidência, diagnóstico, ação segura, critério de escalonamento, replay, validação e owner. Não incluir comando destrutivo sem pré-condição, confirmação e recuperação.

## Qualidade documental

- Cada afirmação operacional possui fonte ou data de verificação.
- Links e nomes resolvem no ambiente certo.
- Fatos, inferências e premissas estão separados.
- Acrônimos e termos de negócio estão definidos.
- Não há segredo, PII ou dado de outro cliente.
- A próxima revisão e o owner estão explícitos.
