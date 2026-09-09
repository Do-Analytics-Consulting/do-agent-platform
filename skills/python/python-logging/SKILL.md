---
name: python-logging
description: Projeta ou revisa logging Python com níveis, contexto estruturado, correlação, redaction e testes de observabilidade. Use ao instrumentar aplicações, bibliotecas, jobs ou investigações de comportamento.
---

# Python Logging

## Entrada

Confirme objetivo operacional, consumidores dos logs, ambiente, formato adotado, retenção, dados sensíveis e critérios de aceite.

## Procedimento

1. Defina evento observável, nível e campos necessários para diagnosticar sem inspecionar dados privados.
2. Use logger nomeado por módulo em bibliotecas; deixe handler, formatter e nível global para a aplicação no ponto de entrada.
3. Padronize correlação (request, job ou trace), componente, operação, resultado e duração quando existirem.
4. Prefira campos estruturados ou mensagens parametrizadas; não construa strings que revelem payloads, tokens, senhas ou PII.
5. Trate exceções com contexto e stack trace no boundary apropriado, sem duplicar o mesmo erro em todas as camadas.
6. Teste nível, campos obrigatórios, redaction e ausência de segredo. Valide volume para não transformar log em custo ou vazamento.

## Critérios bloqueantes

- Bibliotecas não devem configurar o logger raiz nem adicionar handlers globais.
- Segredos, credenciais, headers de autorização e dados pessoais não entram em logs.
- `DEBUG` não é permitido como substituto de auditoria ou telemetria de produção.

## Saída

Entregue política de eventos, configuração e mudança de código, testes de log/redaction, evidências, riscos, premissas e handoffs.

## Referência

Leia [logging-policy.md](references/logging-policy.md) ao decidir níveis, campos e redaction.

## Limites

Não altere retenção, destino centralizado ou acesso a logs de produção sem aprovação humana. Faça handoff para observabilidade e segurança quando necessário.
