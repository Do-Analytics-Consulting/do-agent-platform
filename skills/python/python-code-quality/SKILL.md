---
name: python-code-quality
description: Estabelece e revisa qualidade de código Python com formatação, lint, análise estática, legibilidade e gates verificáveis. Use em implementação, revisão, refatoração ou definição de CI para projetos Python.
---

# Python Code Quality

## Entrada

Confirme escopo da alteração, versão de Python, ferramentas já aprovadas, baseline de qualidade, ambiente e critérios de aceite.

## Procedimento

1. Descubra os comandos, configurações em `pyproject.toml` e convenções existentes antes de introduzir ferramenta nova.
2. Separe erro de corretude, risco de segurança, inconsistência de estilo e preferência subjetiva; priorize os três primeiros.
3. Aplique formatação e lint reprodutíveis. Use autofix somente após revisar o diff e nunca para mascarar teste falho.
4. Reduza complexidade em unidades pequenas, nomes precisos e contratos explícitos; não substitua clareza por abstração desnecessária.
5. Execute a suíte relevante, checagem de tipos quando adotada e os comandos de qualidade documentados pelo projeto.
6. Registre baseline, exceções justificadas e dívida técnica com responsável e prazo; não silencie regras globalmente para resolver caso local.

## Critérios de qualidade

- O mesmo comando produz o mesmo resultado em ambiente limpo.
- Regras têm escopo mínimo e exceções ficam próximas ao motivo.
- Mudanças de comportamento recebem testes; refatoração preserva contrato público.
- Relatório distingue bloqueios, avisos e itens para handoff.

## Saída

Entregue diff revisável, comandos executados e resultados, testes, documentação de regras, evidências, riscos, premissas e pendências.

## Referência

Leia [quality-gates.md](references/quality-gates.md) para selecionar checks e tratar exceções.

## Limites

Não force uma ferramenta como padrão sem compatibilidade e aprovação do projeto. Não altere PROD, credenciais, permissões ou paths proibidos; faça handoff de decisões de CI, segurança ou arquitetura fora do escopo.
