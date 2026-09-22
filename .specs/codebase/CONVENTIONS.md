# Code Conventions

## Organização

- Componentes usam pastas kebab-case e manifestos `manifest.yaml`.
- Agentes mantêm `README.md`, `instructions.md`, `workflow.md`,
  `handoffs.yaml` e avaliações por categoria.
- Skills usam `SKILL.md` com frontmatter YAML validado pelo script da
  plataforma.

## Python

- Funções e variáveis em `snake_case`; constantes em `UPPER_SNAKE_CASE`.
- Tipagem com `list[...]`, `dict[...]` e `Path`; imports padrão antes de
  dependências externas.
- Falhas operacionais do runtime usam `DoAgentError`; validadores acumulam
  mensagens antes de retornar erro.

## Segurança e documentação

- Configurações exibem somente nomes de variáveis, nunca seus valores.
- PROD permanece sem escrita por agentes; mudanças usam branch e PR.
- Documentação descreve estado real (`active`, `planned`, `blocked`) em vez de
  inferir disponibilidade.

