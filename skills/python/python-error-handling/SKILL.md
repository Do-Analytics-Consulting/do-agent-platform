---
name: python-error-handling
description: "Projeta ou revisa tratamento de erros Python: taxonomia de exceções, tradução de fronteiras, contexto, retries e falhas recuperáveis. Use ao implementar fluxos de erro, integrações ou revisão de resiliência."
---

# Python Error Handling

## Entrada

Confirme operação, fronteiras externas, contrato para o chamador, dados sensíveis, semântica de idempotência, ambiente e aceite.

## Procedimento

1. Classifique cada falha como validação, regra de negócio, indisponibilidade transitória, erro de integração ou defeito inesperado.
2. Capture apenas exceções que possam ser tratadas no nível atual. Preserve causa com `raise ... from exc` quando traduzir uma fronteira.
3. Defina exceções de domínio pequenas e previsíveis; não exponha detalhes internos ou credenciais em mensagens ao usuário.
4. Aplique retry somente a falhas transitórias, com timeout, limite, backoff e operação idempotente. Registre tentativa, correlação e decisão.
5. Garanta limpeza com context managers ou `finally`; não transforme erro em sucesso silencioso.
6. Teste caminho feliz, falhas esperadas, exaustão de retry e propagação da causa. Documente código/contrato de erro quando for público.

## Critérios bloqueantes

- Nunca use `except Exception: pass`, `bare except` ou retorno sentinela ambíguo para ocultar falha.
- Não faça retry de validação, autorização, corrupção ou operação não idempotente sem desenho explícito.
- Não registre dados pessoais, tokens ou conteúdo sensível no erro.

## Saída

Entregue taxonomia, mudança implementada, política de retry/timeout, testes, logs/evidências seguros, riscos, premissas e handoffs.

## Referência

Leia [error-boundaries.md](references/error-boundaries.md) antes de criar exceções ou política de retry.

## Limites

Não alterar políticas de produção ou mecanismos de fila sem aprovação humana. Mantenha isolamento de cliente, menor privilégio e handoff para segurança, infraestrutura ou operação fora do escopo.
