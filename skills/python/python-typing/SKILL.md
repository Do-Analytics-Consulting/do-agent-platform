---
name: python-typing
description: Adiciona ou revisa tipagem estática Python em APIs, modelos, coleções e fronteiras externas, com migração incremental e validação. Use ao definir contratos, corrigir erros de tipo ou configurar análise estática em projeto Python.
---

# Python Typing

## Entrada

Confirme versão mínima de Python, checker adotado, modo/configuração atual, API pública, dados dinâmicos, escopo de migração e critérios de aceite.

## Procedimento

1. Inspecione a configuração e o baseline existentes; não ative modo estrito global em código legado sem plano de migração aprovado.
2. Tipifique primeiro fronteiras públicas, retornos, callbacks, configurações e dados que cruzam módulos. Faça tipos refletirem o contrato real.
3. Use `Protocol` para comportamento, `TypedDict` para dicionário estruturado e dataclass/modelo quando o domínio exigir invariantes; não crie classe apenas para satisfazer o checker.
4. Contenha `Any`: localize origem, valide dados externos em runtime e converta para tipo explícito. Anotação não substitui validação de entrada.
5. Preserve compatibilidade e evite importações de tipo que criem ciclo ou custo em runtime; use recursos adequados à versão suportada.
6. Execute checker e testes; registre erros preexistentes, supressões mínimas e plano de redução.

## Critérios bloqueantes

- Não use `Any`, `cast` ou `# type: ignore` para ocultar erro sem justificativa local e verificável.
- Não afirme validação em runtime apenas porque há annotation.
- Não reduza a versão de compatibilidade ou quebre API pública sem aprovação.

## Saída

Entregue contratos anotados, configuração/diagnóstico, testes, evidências do checker, riscos, premissas e handoffs.

## Referência

Leia [typing-boundaries.md](references/typing-boundaries.md) para seleção de tipos e migração gradual.

## Limites

Atue em tipagem Python; faça handoff de schema de API, validação de dados, framework ou migração de compatibilidade que exija decisão de arquitetura.
