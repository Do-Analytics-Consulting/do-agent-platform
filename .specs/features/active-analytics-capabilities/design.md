# Capabilities analíticas ativas — design

**Spec:** `.specs/features/active-analytics-capabilities/spec.md`
**Status:** Approved

## Arquitetura

O catálogo expressa maturidade da plataforma; `.ai/capabilities.yaml` expressa autorização por cliente. O bootstrap materializa apenas as entradas já `active` no template. A composição continua sendo a única transição de uma tecnologia de cliente para `active`, após descoberta/intenção e confirmação.

## Componentes

- `plugins/do-agent/runtime/do_agent.py`: reutiliza a mesma rotina de materialização no bootstrap e no compose.
- `templates/client-project/.ai/`: mantém somente as capabilities base ativas; declara os quatro domínios como planejados.
- `adapters/project-discovery.yaml`: adiciona sinais e intenção Python.
- `agents/application-development/python-application-agent/`: agente genérico Python, separado de Flask.
- `catalog.yaml` e manifests: promovem somente os cinco domínios solicitados e suas dependências diretas.

## Decisões

- Status `active` do catálogo não concede acesso ao cliente; apenas torna o componente elegível.
- `brand` pode materializar skills sem agente.
- O TOML do Codex terá somente `name`, `description` e `developer_instructions`; contratos adicionais viram texto normativo dentro das instruções.
- Nenhum MCP remoto é obrigatório: os testes usam apenas perfis locais ativos.

## Falhas

- Componente ativo ausente ou não ativo: bootstrap/compose bloqueia.
- Artefato local divergente: bloqueia sem sobrescrever.
- Ambiente não permitido: bloqueia antes de materializar.
