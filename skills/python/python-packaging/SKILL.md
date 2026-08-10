---
name: python-packaging
description: Cria, revisa ou migra empacotamento Python com pyproject.toml, metadados, dependências, build e distribuição segura. Use ao preparar biblioteca, aplicação instalável ou processo de release Python.
---

# Python Packaging

## Entrada

Confirme se o alvo é aplicação ou biblioteca, versão mínima de Python, build backend aprovado, índice de pacotes autorizado, política de dependências, ambiente e critérios de aceite.

## Procedimento

1. Inspecione `pyproject.toml`, lockfiles, layout e pipeline existentes antes de trocar gerenciador ou backend.
2. Declare metadados em `[project]`, backend em `[build-system]` e configuração de ferramentas em `[tool]`; mantenha responsabilidades separadas.
3. Defina limites de versão, extras e dependências de desenvolvimento de acordo com compatibilidade e risco conhecidos. Não adicione pacote transitivo sem justificativa.
4. Prefira layout `src/` para distribuição quando aplicável; teste a distribuição construída, não apenas o checkout.
5. Construa em ambiente limpo, instale o artefato, execute smoke tests e valide metadados, licença, versões e arquivos incluídos.
6. Gere release somente com autorização humana, credenciais externas configuradas no ambiente e evidência de versão/repositório alvo.

## Critérios bloqueantes

- Não publique pacote, modifique índice ou use token de release sem aprovação explícita.
- Não declare compatibilidade que a matriz de testes não cobre.
- Não confunda dependência de build, runtime, teste e extra opcional.

## Saída

Entregue `pyproject.toml` e artefatos revisados, relatório de build/instalação, testes, documentação de release, evidências, riscos, premissas e handoffs.

## Referência

Leia [packaging-checklist.md](references/packaging-checklist.md) para campos, build e validação de distribuição.

## Limites

Atue apenas no empacotamento Python. Não publique, rotacione token ou altere infraestrutura de registry sem aprovação humana; faça handoff de CI/CD, segurança de supply chain e operação externa.
