# Runtime Do Agent

O plugin `do-agent` é a porta de entrada do Codex para a governança versionada deste repositório. Ele é instalado uma vez em cada máquina; cada projeto mantém somente sua configuração `.ai/`.

O procedimento completo para preparar uma nova máquina e iniciar ou adotar projetos está em [Instalação e onboarding do Do Agent](do-agent-installation.md).

## Limites operacionais

O runtime executa localmente e sempre busca a plataforma por uma URL HTTPS do GitHub. Em uma pasta nova, ele primeiro entende a intenção declarada do projeto; em um projeto existente, também descobre capabilities por evidências. O bootstrap materializa as bases já ativas no template e omite tecnologias não selecionadas; qualquer capability tecnológica adicional exige confirmação antes de ser registrada e ativada. Power BI Semantic Model e Power BI Report são capabilities diferentes no mesmo PBIP: a segunda materializa o agente PBIR e o MCP de visuais. O runtime materializa somente as skills e os agentes resolvidos e reutiliza o preflight oficial da versão remota.

A descoberta não contém lógica exclusiva de Power BI. O motor interpreta os perfis versionados em `adapters/project-discovery.yaml`; a plataforma pode acrescentar tecnologias e sinais sem alterar o runtime. Uma detecção informa também a maturidade real do conjunto (`ready`, `planned` ou `blocked`). Capability detectada cujo agente ou dependência ainda esteja planejado não é ativada nem materializada. Lacuna correspondente à tarefa atual bloqueia a resolução; uma capability próxima não a substitui implicitamente.

Ainda não fazem parte deste corte: execução automática de subagentes, provisionamento de credenciais, configuração automática de MCPs, escrita em produção, atualização silenciosa e instalação automática de ferramentas externas.

## Prontidão de MCP e owner

O `resolve` preserva `mcp_servers` e acrescenta `mcp_details`: estado, aliases declarados e orientação governada sem tokens, valores de variáveis, URLs privadas ou perfis autenticados. Antes de solicitar instalação, configuração ou login, agentes devem consultar esses detalhes e `.ai/resolved-context.yaml`.

`install-mcp --server <id>` produz um plano sem alterar a máquina. A execução exige `--approve-install <id>` com o mesmo ID: o runtime baixa o commit fixado no catálogo e invoca somente o entrypoint do kit. O plano declara `global` (configuração dos clientes MCP desta máquina) ou `project` (kit/configuração no repositório). Dependências e autenticação exigidas pelo kit são efeitos explícitos do MCP; o runtime não recebe, exibe ou persiste credenciais. MCPs remotos não são instalados por este comando.

Os comandos `init` e `adopt` exigem `--owner`. O owner é persistido em `.ai/project.yaml`; valores ausentes ou placeholders são bloqueados pelo bootstrap e pelo preflight.

## Fluxo

1. Instalar o marketplace e o plugin a partir de uma referência do GitHub.
2. Abrir uma nova tarefa no Codex.
3. Criar uma pasta vazia ou abrir um repositório existente.
4. Em projeto novo, descrever objetivo, tecnologias, fontes de dados e entregáveis; o plano somente leitura apresenta capabilities e lacunas governadas. Em projeto existente, executar descoberta somente leitura e revisar as evidências.
5. Solicitar a inicialização ou adoção com confirmação explícita do cliente, ambiente e capabilities propostas. A intenção confirmada fica em `.ai/project-intent.yaml`.
6. Compor o contexto específico do projeto e abrir uma nova tarefa para carregar skills e agentes.
7. Propor o plano de documentação oficial, revisar os arquivos e aplicar explicitamente quando autorizado.
8. Em cada tarefa, validar o projeto e resolver as capabilities necessárias antes de editar.

Como o repositório é privado, o usuário deve entrar com sua conta GitHub corporativa, ser membro da organização `Do-Analytics-Consulting`, receber ao menos leitura em `do-agent-platform` e autorizar o SSO quando exigido. O transporte Git usado pelo marketplace deve estar autenticado com essa conta. O plugin GitHub do Codex atende às operações de API do agente, mas sua autenticação não é tratada como credencial implícita para essa instalação local. Se `uv` estiver ausente, o Codex pode instalá-lo após confirmação do usuário.

## Documentação oficial de projetos

O comando `documentation` distribui modelos do [guia oficial privado Do-Analytics](https://github.com/Do-Analytics-Consulting/Do-Analytics), fonte única de autoria, na revisão `814b779dc934807786a3ba7f5fb1f614bcf682de`. A plataforma mantém os sete Markdown exatos e seus hashes no [manifesto do snapshot](../templates/project-documentation/manifest.yaml). Cada projeto/cliente mantém repositório próprio; o guia orienta conteúdo e organização sem obrigar sua árvore de pastas. O runtime usa o snapshot da plataforma já obtido pelo transporte normal: não busca o guia separadamente, não altera autenticação nem executa scripts upstream. `init`, `adopt` e `compose` permanecem independentes desta etapa.

Após a composição, planeje com cliente e ambiente confirmados. Os placeholders abaixo devem ser substituídos por valores reais. Fixe `--platform-ref` no commit imutável da plataforma revisado para usar o mesmo conteúdo no plano e na aplicação:

```powershell
& <plugin-root>\runtime\do-agent.ps1 documentation --project <projeto> --confirm-client <cliente> --environment dev --destination docs --platform-ref <commit-imutável-da-plataforma>
& <plugin-root>\runtime\do-agent.ps1 documentation --project <projeto> --confirm-client <cliente> --environment dev --destination docs --platform-ref <mesmo-commit-imutável-da-plataforma> --apply --expected-commit <snapshot_commit-do-plano>
```

Sem `--apply`, o comando apenas planeja. Revise `source`, `snapshot_commit`, `planned`, `created`, `preserved`, `blocked`, `conflicts`, `files`, `review_required` e `status` no resultado. `snapshot_commit` identifica a revisão da plataforma que será confirmada por `--expected-commit`; `source` identifica o guia de origem. Aplique o mesmo plano somente após revisar destinos e pendências; mudança de revisão exige novo plano. A opção `--destination` é relativa ao projeto, padrão `docs`, e pode apontar para a raiz de documentação do artefato existente. Não mova documentos só para reproduzir a árvore do guia.

São selecionados `arquitetura.md`, `fontes-dados.md` e `implantacao.md`. Somente uma capability `power-bi` ou `power-bi-report` efetivamente ativa acrescenta `contexto-negocio.md`, `dicionario-dados.md`, `dicionario-medidas.md` e `avaliacao.md`. Intenção ou detecção de PBIP não ativa essa seleção. O comando verifica integridade do snapshot, permissões `read`/`write`/`never_access`/`never_modify` e acesso ao recibo `.ai/documentation.yaml`. PROD, destinos internos de governança/segredos, escapes da raiz e symlinks/junctions são bloqueados. Corrija o contexto e gere novo plano se houver bloqueios ou conflitos; não contorne validações.

Quando há documentos novos pendentes, o preflight também exige permissões para `.ai/documentation.yaml.pending`, criado exclusivamente como recibo temporário; se esse arquivo já existir, a operação sinaliza conflito e o preserva.

Somente documentos ausentes são criados. Os existentes são preservados mesmo quando diferentes do modelo, com pendência de revisão; a atualização de conteúdo preenchido é manual e passa por PR. O recibo registra, por arquivo realmente criado, repositório, commit, caminho e hash do modelo original, separadamente da origem da plataforma. Documentos preexistentes não recebem proveniência do plugin e reaplicar outra revisão não reatribui a origem dos anteriores. Falha de aplicação desfaz somente arquivos novos e restaura o recibo anterior, preservando conteúdo preexistente.

O comando entrega modelos com placeholders. O especialista preenche a documentação com evidências verificadas; fatos desconhecidos ficam **A confirmar**, com handoff quando necessário. Não copie relatórios reais ou invente dados. Preserve ADRs, evidências, governança e modelos institucionais Word/PowerPoint. Criar modelos não comprova documentação completa, aceite funcional ou execução de QA; não instala CI nem depende da frente transversal de QA, ainda `planned`. Atualizar a revisão distribuída exige sincronização explícita com o guia e PR.

## Evidência mínima

Uma validação do runtime deve registrar:

- URL, referência e commit baixados do GitHub;
- arquivos criados e preservados pelo bootstrap;
- cliente e ambiente confirmados;
- capabilities, agentes, skills e MCPs resolvidos;
- resultado dos testes e das validações do repositório.
