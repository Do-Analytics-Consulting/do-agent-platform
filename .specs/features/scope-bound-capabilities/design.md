# Capabilities vinculadas ao escopo do projeto — design

**Spec:** `.specs/features/scope-bound-capabilities/spec.md`
**Status:** Approved

## Decisões

- O template continua sendo o catálogo de opções. A configuração `.ai` criada para o cliente é uma allowlist: conserva somente entradas `active` no momento do bootstrap.
- Uma capability tecnológica é inserida no projeto somente por `compose`, que já exige evidência ou intenção registrada e confirmação explícita.
- `resolve` planeja a tarefa informada antes de selecionar capabilities. Se o texto da tarefa corresponder a uma lacuna conhecida, a execução é bloqueada; a capability adjacente não é usada como substituta implícita.
- Lacunas são avaliadas pela tarefa atual, não por toda a intenção persistida. Assim, um projeto que também terá visuais ainda pode usar a capability Power BI semântica para DAX.
- A versão do catálogo é a fonte de verdade do snapshot; o runtime a escreve junto ao repositório, ref e commit.

## Componentes

- `plugins/do-agent/runtime/do_agent.py`: filtra o template ao criar `.ai`, valida lacunas na resolução e registra versão.
- `tests/test_do_agent_runtime.py`: cobre allowlist, composição, bloqueio de visuais, DAX permitido e versão.
- `plugins/do-agent/skills/do-agent-bootstrap/SKILL.md`: reforça a resposta obrigatória para lacunas.
- `VERSION`, `pyproject.toml`, `catalog.yaml`, `CHANGELOG.md`, manifesto do plugin: patch release `0.2.2`.
