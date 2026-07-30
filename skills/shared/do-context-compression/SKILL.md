---
name: do-context-compression
description: Compacta contexto de tarefas longas sem perder decisões, evidências ou bloqueios. Use em checkpoints, handoffs, retomadas, troca de agente ou antes de atingir limites de contexto.
---

# Do Context Compression

## Fluxo

1. Preservar objetivo atual, cliente/ambiente confirmado e critérios de aceite.
2. Manter somente decisões vigentes, fatos comprovados e referências `arquivo:linha`.
3. Listar arquivos alterados, validações executadas, bloqueios e próxima ação.
4. Remover cronologia, tentativas descartadas, saudações, repetições e raciocínio já consolidado.
5. Registrar uma incerteza apenas se ela puder mudar a execução.
6. Substituir o contexto anterior pelo pacote compacto; não anexar ambos.

## Pacote padrão

```text
Objetivo | Cliente/ambiente | Decisões | Evidências | Alterações | Validações | Bloqueios | Próxima ação
```

Limitar a 250 palavras por padrão. Exceder apenas por segurança, requisitos extensos ou continuidade impossível sem detalhe adicional. Nunca remover recusas, aprovações pendentes ou restrições de produção.
