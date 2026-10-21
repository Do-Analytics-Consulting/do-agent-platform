---
name: do-agent-bootstrap
description: Descobre, inicializa, adota, compõe ou valida projetos governados pela do-agent-platform. Use quando o usuário pedir para usar o Do Agent em um projeto novo ou existente, ou quando o projeto já contiver `.ai/` da Do Analytics.
---

# Do Agent Bootstrap

Use o runtime incluído neste plugin para obter a plataforma do GitHub e aplicar sua governança no projeto atual. O lançador está em `../../runtime/do-agent.ps1`, relativo a este arquivo.

## Machine Readiness

Antes de executar `setup` ou qualquer `install-mcp`, rode `runtime/do-agent.ps1 readiness check`. O preflight é somente leitura e verifica os runtimes de máquina necessários antes de depender de Python ou `uv`.

- Se tudo estiver `ready`, prossiga normalmente. Em máquina nova, execute `runtime/do-agent.ps1 setup` somente após autorização explícita para preparar o cache local de PyYAML e jsonschema.
- Se houver pendências, apresente antes o plano exato: identificador interno da dependência, pacote `winget` permitido, motivo e MCPs afetados. Peça aprovação explícita e granular para cada identificador; uma aprovação para `nodejs`, por exemplo, não autoriza `python`, `uv` ou `git`.
- Só depois da aprovação exata execute a instalação assistida pelo `readiness install`, rode novamente `readiness check` e retome `setup` ou `install-mcp` somente quando os requisitos relevantes estiverem `ready`.
- O escopo é Windows + `winget`. Sem `winget`, explique a pendência e oriente a instalação manual; não use URLs arbitrárias, `curl`, scripts remotos, npm global ou instalação silenciosa como fallback.
- Nunca instale Power BI Desktop, extensões de IDE, Databricks CLI ou outro software fora da allowlist. Nunca faça login, OAuth, configure perfis, grave credenciais, segredos ou altere PATH manualmente.

## Projeto novo ou existente

- Use `init` somente para diretório inexistente ou vazio. Antes de pedir dados do cliente, pergunte em linguagem natural qual problema o projeto resolve, tecnologias, fontes de dados e entregáveis. Não peça credenciais nem segredos.
- Use `adopt` para repositório existente.
- Em projeto novo ou vazio, execute `plan` com a resposta. É somente leitura: apresente capabilities candidatas e sua maturidade (`ready`, `planned` ou `blocked`), além de lacunas da plataforma. Não invente conectores, agentes ou alternativas que não estejam governados.
- Em projeto existente, execute `discover` antes de solicitar os dados do cliente. A descoberta é somente leitura e orientada pelos perfis versionados da plataforma: apresente todas as capabilities propostas, as evidências e a maturidade (`ready`, `planned` ou `blocked`).
- Antes de executar, obtenha `client_id`, nome do cliente, owner e ambiente (`local`, `dev`, `hml` ou `prod`). Exija confirmação explícita do `client_id`.
- Exija também confirmação explícita de cada capability proposta. Evidência permite propor, nunca ativar silenciosamente.
- Informe ao usuário os arquivos propostos. A execução cria `.ai/` e cria `AGENTS.md` somente quando ele não existe; nunca substitui `.ai/` ou `AGENTS.md` existentes.

```powershell
& <plugin-root>\runtime\do-agent.ps1 plan --project <projeto> --intent "<objetivo, tecnologias, dados e entregáveis>"
& <plugin-root>\runtime\do-agent.ps1 init --project <projeto> --client-id <cliente> --display-name <nome> --owner <responsável> --environment dev --confirm-client <cliente> --intent "<objetivo confirmado>"
```

Troque `init` por `adopt` para um repositório existente.

O bootstrap materializa imediatamente as capabilities que já chegam `active` no template, incluindo suas dependências transitivas; isso entrega as bases `token-efficiency`, `brand` e `do-spec-driven` sem exigir uma descoberta artificial. O projeto cliente é uma allowlist: capabilities tecnológicas não confirmadas não devem aparecer como `planned`. Depois da adoção ou inicialização, execute `compose` somente com as capabilities confirmadas e marcadas como `ready`; a composição as registra, ativa, copia apenas as skills resolvidas para `.agents/skills` e cria os agentes Codex correspondentes em `.codex/agents`. Uma capability detectada, mas ainda `planned` ou `blocked` na plataforma, deve ser explicada ao usuário e não pode ser ativada. Para páginas, visuais, dashboard, PBIR ou temas, proponha e componha `power-bi-report`; ela usa o agente de relatórios e `power-bi-report-local`, sem ampliar indevidamente o agente de modelo semântico. Conflitos locais bloqueiam a execução; não sobrescreva conteúdo existente.

```powershell
& <plugin-root>\runtime\do-agent.ps1 discover --project <projeto>
& <plugin-root>\runtime\do-agent.ps1 compose --project <projeto> --confirm-client <cliente> --environment dev --approve-capability <id>
```

Ao concluir `compose`, informe que uma nova tarefa do Codex é necessária para carregar as skills e os agentes específicos do projeto.

## Documentação após composição

Após `compose`, proponha o plano explícito de documentação oficial. `init`, `adopt` e `compose` continuam independentes desse comando. A fonte única de autoria é o [guia privado Do-Analytics](https://github.com/Do-Analytics-Consulting/Do-Analytics), revisão `814b779dc934807786a3ba7f5fb1f614bcf682de`; o runtime usa o snapshot de sete Markdown distribuído na plataforma, sem buscar o guia separadamente nem mudar autenticação.

```powershell
& <plugin-root>\runtime\do-agent.ps1 documentation --project <projeto> --confirm-client <cliente> --environment dev --destination docs --platform-ref <commit-imutável-da-plataforma>
& <plugin-root>\runtime\do-agent.ps1 documentation --project <projeto> --confirm-client <cliente> --environment dev --destination docs --platform-ref <mesmo-commit-imutável-da-plataforma> --apply --expected-commit <snapshot_commit-do-plano>
```

O primeiro comando é somente leitura. Apresente os arquivos planejados, preservados, bloqueados e conflitos antes de aplicar. Use a mesma revisão imutável da plataforma e o `snapshot_commit` retornado pelo plano. `--destination` é relativo ao projeto e opcional (padrão `docs`); pode apontar para a raiz de documentação do artefato já existente, sem impor a hierarquia do guia. Respeite permissões inclusive para `.ai/documentation.yaml`; PROD, escapes de raiz e links/junctions são bloqueados.

São três modelos comuns (`arquitetura.md`, `fontes-dados.md`, `implantacao.md`) e quatro adicionais somente com `power-bi` ou `power-bi-report` efetivamente ativa (`contexto-negocio.md`, `dicionario-dados.md`, `dicionario-medidas.md`, `avaliacao.md`). Nunca ative capability para obter modelos. O comando cria ausentes e preserva existentes; diferenças exigem revisão manual por PR. O recibo `.ai/documentation.yaml` registra fontes apenas dos documentos realmente criados, sem reatribuir origem em reaplicações. Encaminhe o preenchimento ao especialista com `do-documentation`: fatos verificados, desconhecidos **A confirmar**, nenhuma cópia de relatório real. Modelos criados não comprovam documentação concluída nem aceite/QA. Preserve ADRs, evidências e modelos Word/PowerPoint.

## Trabalho em projeto governado

Antes de planejar, usar ferramentas ou editar:

1. Leia `.ai/project.yaml`, `.ai/capabilities.yaml` e `.ai/permissions.yaml`. `never_access` proíbe leitura e escrita; `never_modify` proíbe escrita, mesmo quando `read` ou `write` contêm `**`.
2. Identifique a capability configurada que corresponde à tarefa. Se ela ainda não estiver ativa, execute `discover`, apresente as evidências e peça confirmação antes de `compose`; nunca habilite por inferência silenciosa.
3. Execute `validate` com o cliente e ambiente confirmados.
4. Execute `resolve`, passando cada capability selecionada com `--capability`.
5. Consulte `mcp_details` e `cli_details` no resultado de `resolve` e em `.ai/resolved-context.yaml` antes de alegar ausência de MCP/CLI ou solicitar instalação, configuração ou autenticação. Use somente os agentes, skills, MCPs e CLIs retornados; os detalhes são orientação, não autorização para instalar, fazer login ou gravar credenciais.
6. Antes de cada `install-mcp`, execute `readiness check` e avalie somente os requisitos de máquina declarados para aquele MCP. Se algo faltar, siga o plano e a aprovação granular de Machine Readiness; não inicie o kit enquanto a revalidação não estiver `ready`.
7. Para `pbi-cli` e `powerbi-desktop-bridge`, use `install-cli` somente em capability Power BI ativa. Primeiro obtenha o plano sem `--approve-install`; depois execute com o mesmo ID aprovado. O runtime usa versões fixas do PyPI do projeto e do registro npm oficial, verifica a versão no `PATH` e atualiza `cli_details`. O Bridge requer Node.js 20+. Não execute `pbi-cli skills install`: ele altera o Claude Code global. As 13 skills `pbi-cli-*` adaptadas para Codex são copiadas por `compose` para `.agents/skills`, separadas por domínio de modelo e relatório; confirme que a CLI está pronta antes de usá-las.

```powershell
& <plugin-root>\runtime\do-agent.ps1 resolve --project <projeto> --confirm-client <cliente> --environment dev --capability <id> --task "<tarefa>"
& <plugin-root>\runtime\do-agent.ps1 install-cli --project <projeto> --confirm-client <cliente> --environment dev --tool pbi-cli
& <plugin-root>\runtime\do-agent.ps1 install-cli --project <projeto> --confirm-client <cliente> --environment dev --tool pbi-cli --approve-install pbi-cli
```

O resultado deve registrar `repository`, `ref` e `commit`. Não substitua a origem remota por um checkout local. Falhas de download, validação ou autorização bloqueiam a execução; não contorne o runtime.
