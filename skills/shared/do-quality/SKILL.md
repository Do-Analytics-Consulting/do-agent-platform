---
name: do-quality
description: Define aceite observável e revisa evidências de qualidade para mudanças da Do Analytics. Use ao planejar verificação, revisar PR ou decidir se uma entrega pode avançar.
---

# Do Quality

## Procedimento

1. Converta o pedido em comportamentos verificáveis: entrada, resultado esperado, bordas e falhas que devem bloquear a entrega.
2. Classifique o risco da mudança: dados, segurança, custo, disponibilidade, interface e reversibilidade. Escolha testes proporcionais; não use cobertura ou quantidade de casos como substituto de comportamento.
3. Compare diff, critérios de aceite e testes. Confirme que o teste falharia sem a correção e que fixtures representam o contrato real sem dados de cliente.
4. Execute ou peça os gates pertinentes ao projeto. Separe resultado local, CI e UAT; registre comando, ambiente, versão e limite de cada evidência.
5. Revise documentação, migração, rollback e observabilidade quando o comportamento afetar usuários ou operação.
6. Liste achados por impacto com arquivo e cenário. O responsável pela implementação corrige; o revisor reavalia o resultado.

## Decisão

Marque `aprovado`, `bloqueado` ou `condicional`, citando os critérios ainda sem evidência. Um check estrutural verde não prova regra de negócio, execução remota ou experiência visual. Faça handoff quando a verificação exigir especialista ou ambiente indisponível.

Exemplo: CI Fabric verde para `.platform` e Notebook confirma estrutura e fluxo da Action. Sem workspace, marque execução e resultado de dados como não verificados; não transforme isso em aceite funcional.
