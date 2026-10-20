---
name: do-environment-management
description: Confirma ambiente e alvo efetivo de ferramentas, credenciais e deploys Do. Use ao configurar LOCAL, DEV, HML ou PROD e antes de operações remotas.
---

# Do Environment Management

## Procedimento

1. Leia `.ai/project.yaml`, confirmação do cliente e política de ambiente. Compare o ambiente declarado com o alvo efetivo de CLI, perfil, workspace, endpoint ou MCP.
2. Separe configuração por cliente e ambiente. Não reutilize token, perfil, cache sensível ou conexão entre clientes; mantenha segredos no gerenciador autorizado.
3. Em LOCAL/DEV, limite escrita ao projeto e recurso confirmados. Em HML, identifique janela, aprovação e rollback exigidos. Em PROD, agentes fazem somente leitura; mudança segue aprovação e processo humano.
4. Antes de executar, mostre alvo, identidade, operação, efeitos e reversão. Um projeto marcado `local` pode apontar para serviço remoto; valide ambos.
5. Após a operação, registre ambiente real, versão, resultado e evidência sem valores secretos. Bloqueie divergência entre declaração e alvo.

## Saída

Entregue matriz cliente × ambiente × recurso × permissão, evidência da confirmação, riscos e handoff para o dono da infraestrutura quando a mudança ultrapassar o projeto.

Exemplo: `.ai/project.yaml` marcado `local` e um MCP Dataverse autenticado no tenant do cliente exigem confirmação do tenant, ambiente e identidade remotos antes de qualquer gravação.
