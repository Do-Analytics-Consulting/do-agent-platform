---
name: python-testing
description: Projeta, implementa e revisa testes Python com isolamento, fixtures, parametrização, mocks e evidências de comportamento. Use ao criar testes, corrigir falhas, estruturar suíte ou avaliar cobertura de uma mudança Python.
---

# Python Testing

## Entrada

Confirme comportamento observável, contrato público, riscos, ambiente, dados/integrações autorizados, framework já adotado e critérios de aceite.

## Procedimento

1. Converta o aceite em cenários observáveis: sucesso, bordas, erro esperado, regressão e segurança relevante.
2. Escolha o menor nível que dá confiança: unitário para regra isolada, integração para fronteira real e ponta a ponta somente para fluxo crítico.
3. Isole tempo, aleatoriedade, filesystem, rede e serviços externos. Use fixtures com escopo mínimo e cleanup explícito.
4. Parametrize variações relevantes; use dados legíveis e factories quando o setup ocultar a intenção do teste.
5. Mockeie fronteiras externas, não a própria lógica sob teste. Verifique contrato/interação apenas quando ela for parte do comportamento.
6. Execute testes afetados e a suíte apropriada; trate flakiness como defeito, não com retry cego. Use cobertura como sinal, não meta isolada.

## Critérios bloqueantes

- Teste não depende de PROD, segredo, clock real ou ordem global sem autorização explícita.
- Não aceite teste que passa sem exercitar a asserção relevante.
- Não remova caso de regressão para “desbloquear” pipeline sem análise e aprovação.

## Saída

Entregue cenários e testes, comando/resultados, cobertura ou justificativa, evidências, riscos, premissas, documentação e handoffs.

## Referência

Leia [testing-patterns.md](references/testing-patterns.md) ao definir isolamento, fixtures, mocks ou escopo de suíte.

## Limites

Atue apenas em testes Python. Não acesse PROD, dados reais de cliente ou serviços pagos sem aprovação humana; faça handoff de testes de segurança, carga ou infraestrutura especializados.
