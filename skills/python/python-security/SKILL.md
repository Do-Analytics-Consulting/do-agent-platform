---
name: python-security
description: "Avalia e implementa segurança em código Python: entradas não confiáveis, serialização, subprocessos, segredos, dependências e controles verificáveis. Use em desenvolvimento, revisão ou correção de risco de aplicação Python."
---

# Python Security

## Entrada

Confirme ativos, dados classificados, fronteiras de confiança, superfícies de entrada, dependências, ambiente autorizado e critérios de aceite.

## Procedimento

1. Modele de onde vêm dados e código: request, arquivo, fila, banco, variável de ambiente, CLI, rede e dependência.
2. Valide e normalize entrada no boundary; aplique allowlist, limites de tamanho/tempo e autorização antes de efeitos colaterais.
3. Evite avaliação dinâmica e desserialização insegura. Não use `pickle` com dado não confiável; use parser seguro e formato com contrato explícito.
4. Para subprocesso, prefira API sem shell, argumentos como lista, caminho permitido e mínimo privilégio. Não construa comando com entrada externa.
5. Mantenha segredos fora do repositório, parâmetros e logs. Use configuração de ambiente autorizada e redija evidências.
6. Revise versões/dependências, execute testes de abuso e reporte vulnerabilidades, impacto, correção e risco residual sem expor exploração acionável.

## Critérios bloqueantes

- Não introduza `eval`, `exec`, shell com interpolação, deserialização insegura ou segredo hard-coded.
- Não contorne validação, autorização ou verificação de certificado para “resolver” integração.
- Não teste ataque contra ambiente ou dados externos sem autorização explícita.

## Saída

Entregue ameaças e controles, alteração revisada, testes, evidências redigidas, riscos residuais, premissas e handoffs para segurança.

## Referência

Leia [secure-coding-checklist.md](references/secure-coding-checklist.md) ao tratar entrada, subprocesso, serialização ou segredo.

## Limites

Esta skill não autoriza pentest, acesso a PROD, mudança de permissões ou divulgação de vulnerabilidade. Preserve menor privilégio e faça handoff para o responsável de segurança.
