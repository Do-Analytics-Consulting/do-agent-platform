# Do Agent Platform

Plataforma da Do Analytics para governar agentes especialistas, skills, MCPs e políticas, com menor privilégio, isolamento de clientes e ambientes LOCAL/DEV/HML/PROD.

Consulte o [status da plataforma](docs/platform-status.md) para entregas publicadas, evidências operacionais e próximos passos.

Para trabalhar com agentes em um projeto, siga o [guia de uso da plataforma](docs/do-agent-usage-guide.md): da adoção e do preflight à implementação, revisão, PR e handoff.

Para avaliar entregas com critérios de aceite e evidências, use o [QA de projetos](docs/project-qa.md), composto explicitamente por `project-qa`.

## Arquitetura

```mermaid
flowchart LR
 U["Gestor/revisor"] --> O["Orquestrador"]
 O --> A["Especialistas"]
 A --> S["Skills"]
 A --> M["MCPs"]
 P["Policies/contratos"] --> A
 A --> G["Branch + PR + CI"]
 G --> H["Aprovação humana"]
```

Agente é papel delimitado; skill é procedimento; MCP é integração registrada; policy é regra bloqueante.

## Fluxo

```mermaid
flowchart TD
 D["Demanda"] --> C["Domínios e riscos"] --> W["Pacotes"] --> E["Especialistas"] --> Q["Testes/evidências"] --> PR["PR"] --> H["Humano"] --> P["PROD"]
```

## Relação com Git

```mermaid
flowchart LR
 A["Manifesto"] --> S["Skills"]
 A --> M["MCP profile"]
 A --> O["Ownership"]
 S --> X["Artefatos"]
 M --> X
 O --> CI["CI"]
 X --> CI --> PR["PR"]
```

## Uso

Instale Python 3.12, crie `.venv` e rode `pip install -e .[dev]`. Valide com `python scripts/validate_all.py`, `pytest`, `ruff check .` e `mypy`.

Crie agente com `python generators/new-agent/create_agent.py --id novo-agente --domain internal-operations --type specialist --owner do-analytics`. Crie skill com `python generators/new-skill/create_skill.py --id nova-skill --category shared --owner do-analytics`.

Para cliente, copie `templates/client-project`, preencha `.ai` e mantenha segredos fora do Git. Selecione perfis MCP e use variáveis de ambiente. PROD é read-only para agentes e exige aprovação humana.

O plugin `do-agent` automatiza esse bootstrap no Codex. Instale o marketplace a partir do GitHub com `codex plugin marketplace add Do-Analytics-Consulting/do-agent-platform --ref main` e depois execute `codex plugin add do-agent@do-analytics`. Abra uma nova tarefa para inicializar uma pasta vazia ou adotar um repositório existente. O bootstrap já materializa as bases ativas (`token-efficiency`, `brand` e `do-spec-driven`); Power BI, Fabric, Databricks, Python e Power Automate ficam disponíveis para descoberta e composição após confirmação explícita. O runtime continua local, mas usa e registra um snapshot versionado desta plataforma obtido do GitHub. O MCP local de autoria Desktop exige [instalação por máquina](mcp/servers/power-automate-desktop/README.md). Consulte o [guia de instalação e onboarding](docs/do-agent-installation.md) e os [limites operacionais](docs/do-agent-runtime.md).

Em `init` ou `adopt`, informe um `--owner` explícito e válido. O `resolve` preserva a lista compatível de MCPs e acrescenta `mcp_details` com estado e orientação sanitizada; consulte esses detalhes antes de pedir instalação, configuração ou autenticação. Para um MCP local habilitado, `install-mcp --server <id>` mostra o plano; repita o ID em `--approve-install <id>` para baixar o commit governado do kit e executar seu instalador. O plano informa se o MCP opera em escopo global ou por projeto.

Para documentos e apresentações institucionais, use os modelos oficiais versionados em `templates/do-analytics/`. As skills `do-doc`, `do-slides` e `do-brand` tratam esses arquivos como referência visual antes de criar novos artefatos.

Para documentação técnica de projetos, o [guia oficial Do-Analytics](https://github.com/Do-Analytics-Consulting/Do-Analytics) permanece a fonte única de autoria. Após `compose`, proponha o [plano `documentation` e sua aplicação explícita](docs/do-agent-runtime.md#documentação-oficial-de-projetos): modelos ausentes são criados com proveniência, documentos existentes são preservados e o especialista completa o conteúdo com evidências.

Em projeto governado, antes de qualquer planejamento, uso de ferramenta ou alteração, execute o preflight do runtime com confirmação explícita: `& <plugin-root>\runtime\do-agent.ps1 validate --project <projeto> --confirm-client <client_id> --environment <ambiente>`. Ele usa o snapshot remoto da plataforma e mostra a matriz efetiva (`Ativo`, `Desativado`, `Planejado` ou `Bloqueado`) das capabilities configuradas; o script interno `client_preflight.py` não é copiado para clientes.

A política `policies/token-efficiency.yaml` aplica busca seletiva, compressão de contexto e entrega concisa. Cada cliente pode ajustar os limites em `.ai/token-budget.yaml`; segurança, precisão e pedidos explícitos sempre podem exceder o orçamento.

Todas as mudanças usam branch/PR. Configure `.github/branch-protection.md`. Para versão, atualize VERSION, catálogo e changelog, valide e só então crie release aprovada. Para nova área, use os geradores, ownership e avaliações. Veja `CONTRIBUTING.md` e `docs/`.
