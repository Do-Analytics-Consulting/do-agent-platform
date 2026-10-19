---
name: do-testing
description: Deriva testes observáveis do aceite e do risco de uma mudança Do. Use ao criar ou revisar testes, regressões e evidências de CI ou UAT.
---

# Do Testing

## Procedimento

1. Derive cenários do critério de aceite: sucesso, borda, falha esperada, regressão e autorização. Escolha o menor nível que verifica o comportamento.
2. Reuse o framework e a estrutura do projeto. Isole rede, relógio, filesystem e serviços externos; use dados sintéticos.
3. Faça o teste provar a falha: verifique a asserção relevante e, em correção de bug, confirme que ela falha sem a correção quando viável.
4. Inclua integração ou UAT quando o risco está na fronteira real; um mock não prova credencial, renderização, serviço remoto ou regra de negócio.
5. Execute a suíte pertinente e registre comando, ambiente, resultado e casos não cobertos. Não esconda falha com skip ou retry sem causa investigada.

## Saída

Entregue cenários, testes, evidência de execução, riscos residuais e handoff para especialidade ou ambiente que não possa verificar localmente.
