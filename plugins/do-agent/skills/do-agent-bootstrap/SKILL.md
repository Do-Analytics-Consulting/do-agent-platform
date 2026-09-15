---
name: do-agent-bootstrap
description: Descobre, inicializa, adota, compõe ou valida projetos governados pela do-agent-platform. Use quando o usuário pedir para usar o Do Agent em um projeto novo ou existente, ou quando o projeto já contiver `.ai/` da Do Analytics.
---

# Do Agent Bootstrap

Use o runtime incluído neste plugin para obter a plataforma do GitHub e aplicar sua governança no projeto atual. O lançador está em `../../runtime/do-agent.ps1`, relativo a este arquivo.

Antes de chamar o lançador, verifique se `uv` está disponível. Se não estiver, explique que ele é uma dependência local do runtime e peça autorização para o Codex instalá-lo; nunca instale software silenciosamente. Em máquina nova, execute `runtime/do-agent.ps1 setup` somente após obter autorização explícita para preparar o cache local de PyYAML e jsonschema. Retome o bootstrap somente depois de confirmar a instalação/preparação.

## Projeto novo ou existente

- Use `init` somente para diretório inexistente ou vazio. Antes de pedir dados do cliente, pergunte em linguagem natural qual problema o projeto resolve, tecnologias, fontes de dados e entregáveis. Não peça credenciais nem segredos.
- Use `adopt` para repositório existente.
- Em projeto novo ou vazio, execute `plan` com a resposta. É somente leitura: apresente capabilities candidatas e sua maturidade (`ready`, `planned` ou `blocked`), além de lacunas da plataforma. Não invente conectores, agentes ou alternativas que não estejam governados.
- Em projeto existente, execute `discover` antes de solicitar os dados do cliente. A descoberta é somente leitura e orientada pelos perfis versionados da plataforma: apresente todas as capabilities propostas, as evidências e a maturidade (`ready`, `planned` ou `blocked`).
- Antes de executar, obtenha `client_id`, nome do cliente e ambiente (`local`, `dev`, `hml` ou `prod`). Exija confirmação explícita do `client_id`.
- Exija também confirmação explícita de cada capability proposta. Evidência permite propor, nunca ativar silenciosamente.
- Informe ao usuário os arquivos propostos. A execução cria `.ai/` e cria `AGENTS.md` somente quando ele não existe; nunca substitui `.ai/` ou `AGENTS.md` existentes.

```powershell
& <plugin-root>\runtime\do-agent.ps1 plan --project <projeto> --intent "<objetivo, tecnologias, dados e entregáveis>"
& <plugin-root>\runtime\do-agent.ps1 init --project <projeto> --client-id <cliente> --display-name <nome> --environment dev --confirm-client <cliente> --intent "<objetivo confirmado>"
```

Troque `init` por `adopt` para um repositório existente.

O bootstrap materializa imediatamente as capabilities que já chegam `active` no template, incluindo suas dependências transitivas; isso entrega as bases `token-efficiency`, `brand` e `do-spec-driven` sem exigir uma descoberta artificial. O projeto cliente é uma allowlist: capabilities tecnológicas não confirmadas não devem aparecer como `planned`. Depois da adoção ou inicialização, execute `compose` somente com as capabilities confirmadas e marcadas como `ready`; a composição as registra, ativa, copia apenas as skills resolvidas para `.agents/skills` e cria os agentes Codex correspondentes em `.codex/agents`. Uma capability detectada, mas ainda `planned` ou `blocked` na plataforma, deve ser explicada ao usuário e não pode ser ativada. Para páginas, visuais, dashboard, PBIR ou temas, proponha e componha `power-bi-report`; ela usa o agente de relatórios e `power-bi-report-local`, sem ampliar indevidamente o agente de modelo semântico. Conflitos locais bloqueiam a execução; não sobrescreva conteúdo existente.

```powershell
& <plugin-root>\runtime\do-agent.ps1 discover --project <projeto>
& <plugin-root>\runtime\do-agent.ps1 compose --project <projeto> --confirm-client <cliente> --environment dev --approve-capability <id>
```

Ao concluir `compose`, informe que uma nova tarefa do Codex é necessária para carregar as skills e os agentes específicos do projeto.

## Trabalho em projeto governado

Antes de planejar, usar ferramentas ou editar:

1. Leia `.ai/project.yaml` e `.ai/capabilities.yaml`.
2. Identifique a capability configurada que corresponde à tarefa. Se ela ainda não estiver ativa, execute `discover`, apresente as evidências e peça confirmação antes de `compose`; nunca habilite por inferência silenciosa.
3. Execute `validate` com o cliente e ambiente confirmados.
4. Execute `resolve`, passando cada capability selecionada com `--capability`.
5. Consulte `mcp_details` no resultado de `resolve` e em `.ai/resolved-context.yaml` antes de alegar ausência de MCP ou solicitar instalação, configuração ou autenticação. Use somente os agentes, skills e MCPs retornados; os detalhes são orientação, não autorização para instalar, fazer login ou gravar credenciais.

```powershell
& <plugin-root>\runtime\do-agent.ps1 resolve --project <projeto> --confirm-client <cliente> --environment dev --capability <id> --task "<tarefa>"
```

O resultado deve registrar `repository`, `ref` e `commit`. Não substitua a origem remota por um checkout local. Falhas de download, validação ou autorização bloqueiam a execução; não contorne o runtime.
