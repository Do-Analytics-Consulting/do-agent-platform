---
name: do-git-delivery
description: Prepara mudanças Do em branch e PR com ownership, diff revisável, CI e rollback. Use antes de commit, push, revisão ou integração.
---

# Do Git Delivery

## Procedimento

1. Leia `git status`, branch, base, ownership e arquivos locais antes de editar. Preserve trabalho preexistente e use branch do ator autorizado.
2. Revise todos os paths alterados, inclusive origem e destino de renames. Não inclua arquivos fora do escopo, segredos, dados de cliente ou artefatos temporários.
3. Organize commits por mudança verificável. Cada commit deve manter contratos, testes, documentação e configuração coerentes; não use commit para mascarar gate vermelho.
4. Rode validações pertinentes e registre resultados. Na PR, descreva problema, comportamento final, evidências, riscos, premissas, migração e rollback quando aplicável.
5. Confira o diff final contra a base e o estado dos checks. Responda a achados com correção pelo responsável, nova verificação e revisão independente.
6. Integração, release e PROD seguem aprovação humana e proteção da branch; não faça push direto em `main`.

## Saída

Informe branch, commits/PR, paths, checks executados e pendências. Se ownership ou changelog bloquear, corrija o escopo ou faça handoff; não contorne a política.

Exemplo: mover `policies/regra.yaml` para um path autorizado ao especialista ainda altera a origem proibida. Revise os dois lados do rename antes do commit.
