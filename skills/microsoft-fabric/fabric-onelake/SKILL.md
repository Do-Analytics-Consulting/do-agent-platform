---
name: fabric-onelake
description: Projetar, inspecionar e operar organização de dados e shortcuts no Microsoft OneLake, incluindo paths, ownership, acesso efetivo, disponibilidade, lineage e prevenção de cópias. Usar para decisões de compartilhamento entre workspaces e domínios ou troubleshooting de acesso OneLake. Não usar como substituto de segurança do workload ou transformação de dados.
---

# Fabric OneLake

## Fluxo obrigatório

1. Confirmar cliente, ambiente, workspace/item, origem, consumidor, owner e finalidade.
2. Inspecionar item, path, tipo de dado, shortcuts existentes e permissões efetivas antes de alterar.
3. Decidir entre dado físico, shortcut e cópia usando [references/onelake-operations.md](references/onelake-operations.md).
4. Validar acesso na origem e no caminho de consumo, incluindo workspace, item, OneLake e compute.
5. Verificar disponibilidade, região, latência, retenção, lineage e plano de contingência.
6. Após alteração autorizada, confirmar resolução do path e teste positivo/negativo de acesso sem expor dados.

## Regras

- Tratar OneLake como lago lógico compartilhado; organizar por domínio e produto com ownership explícito.
- Shortcut referencia dado e preserva dependência da origem; não assumir que copia, isola ou concede acesso.
- Não encadear shortcuts para representar transformação entre camadas.
- Não mover/renomear path publicado sem inventário de consumidores e plano de compatibilidade.
- Não criar cópia para contornar owner, ACL ou indisponibilidade sem decisão arquitetural.

## Evidência mínima

Origem/destino, tipo de shortcut ou dado, owner, consumidores, permissões efetivas, teste de acesso, lineage, dependências, risco e rollback.

## Entrada

Objetivo, contexto do cliente, ambiente, workspaces e itens autorizados, caminhos/shortcuts, origem, consumidores, permissões, classificação dos dados e critérios de aceite.

## Saída

Configuração ou desenho OneLake versionável, testes de acesso e resolução de caminho, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Encaminhar ACL/roles a `fabric-security`, tabela Delta a `fabric-lakehouse` e cópia física a `fabric-copy-job`. Mudança destrutiva ou acesso PROD exige aprovação.

## Fontes

- Microsoft Learn: [OneLake documentation](https://learn.microsoft.com/en-us/fabric/onelake/)
- Microsoft Learn: [Fabric permission model](https://learn.microsoft.com/en-us/fabric/security/permission-model)
