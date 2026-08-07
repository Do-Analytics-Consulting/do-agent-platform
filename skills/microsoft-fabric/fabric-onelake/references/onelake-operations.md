# Operações OneLake

## Decisão

| Opção | Usar quando | Risco principal |
|---|---|---|
| Dado físico no item | O produto é owner e controla lifecycle | Duplicação e retenção |
| Shortcut | O produtor permanece owner e o consumidor aceita dependência | Acesso/disponibilidade da origem |
| Cópia | Isolamento, desempenho, região ou contrato exigem materialização | Divergência e custo |

## Inventário de shortcut

Registrar workspace/item consumidor, path, tipo e localização da origem, owner, identidade, método de autenticação, escopo de acesso, consumidores, SLA e contingência. Não registrar credencial.

## Diagnóstico de acesso

1. Confirmar identidade efetiva do acesso.
2. Confirmar permissão de workspace e item.
3. Confirmar role/ACL OneLake no path ou tabela.
4. Confirmar permissão do compute usado pelo consumidor.
5. Confirmar que a origem do shortcut está disponível e autoriza a identidade.
6. Testar o menor path/objeto possível e comparar usuário autorizado versus não autorizado.

## Mudanças de path

Antes de renomear, mover ou remover, levantar shortcuts, notebooks, pipelines, endpoints SQL e modelos consumidores. Aplicar compatibilidade ou atualizar dependências em ordem; validar depois e manter rollback.

## Falhas comuns

- Papel do workspace concedido, mas dado continua negado: revisar item/OneLake/compute.
- Shortcut visível e conteúdo negado: revisar a origem e identidade.
- Path funciona no Spark e falha em outro engine: verificar superfície e permissão efetivas.
- Dados divergentes após cópia: ausência de contrato de sincronização; não tratar como shortcut.
