---
name: validate-fabric-project
description: Validar projetos Microsoft Fabric antes de promoção, verificando contexto, definições, dependências, dados, idempotência, segurança, capacidade, observabilidade, CI/CD, documentação, smoke test e rollback. Usar como quality gate de projetos Fabric ou revisão de prontidão. Não usar para corrigir silenciosamente artefatos nem aprovar PROD.
---

# Validate Fabric Project

## Fluxo obrigatório

1. Confirmar cliente, ambiente, commit/versão, itens em escopo, owner, critérios de aceite e matriz de capacidades.
2. Inventariar artefatos e dependências reais; comparar com documentação e escopo declarado.
3. Executar a matriz em [references/validation-matrix.md](references/validation-matrix.md), marcando cada controle como aprovado, reprovado, não aplicável ou não verificável.
4. Validar definições e contratos antes de qualquer execução; usar somente dados e capacidades autorizados.
5. Executar testes em DEV/HML: happy path, reexecução, falha controlada, segurança negativa e smoke pós-deploy quando aplicável.
6. Reconciliar resultados no destino e coletar evidência reproduzível sem segredo ou dado sensível.
7. Classificar achados por severidade e bloquear promoção por falha crítica/alta ou evidência ausente em controle obrigatório.
8. Emitir relatório e handoff. O revisor não corrige silenciosamente nem concede aprovação humana.

## Resultado obrigatório

- Escopo e versão validados.
- Matriz de controles com evidência e responsável.
- Testes executados, resultado e limitações.
- Achados, severidade, impacto e ação recomendada.
- Riscos aceitos, premissas e itens não verificáveis.
- Decisão técnica: `pass`, `pass_with_conditions` ou `fail`.
- Aprovação humana separada quando houver PROD.

## Critérios bloqueantes

Bloquear por contexto de cliente divergente, segredo exposto, permissão excessiva, escrita em ambiente errado, schema incompatível, duplicação em reexecução, reconciliação divergente, dependência ausente, rollback inexistente para mudança material ou evidência insuficiente.

## Entrada

Objetivo, contexto do cliente, ambiente, repositório ou workspace autorizado, versão e artefatos sob validação, critérios de aceite, regras aplicáveis, evidências disponíveis e escopo de teste.

## Saída

Relatório de validação versionável, resultados de testes e severidades, documentação, evidências, riscos residuais, premissas, decisões e handoffs.

## Limites

Encaminhar correções à skill proprietária e revisão de segurança/qualidade aos agentes correspondentes. Não alterar artefato sob revisão, mascarar falha, reduzir severidade sem evidência ou acessar PROD.

## Fontes

- Microsoft Learn: [Data lifecycle in Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/data-lifecycle)
- Microsoft Learn: [Fabric security overview](https://learn.microsoft.com/en-us/fabric/security/security-overview)
- Microsoft Learn: [CI/CD network security](https://learn.microsoft.com/en-us/fabric/cicd/cicd-security)
