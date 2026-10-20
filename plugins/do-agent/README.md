# Do Agent

Plugin do Codex para descobrir, inicializar, adotar, compor, validar e resolver o contexto de projetos governados pela `do-agent-platform`.

## Instalação pelo GitHub

```powershell
codex plugin marketplace add Do-Analytics-Consulting/do-agent-platform --ref main
codex plugin add do-agent@do-analytics
```

Abra uma nova tarefa no Codex depois da instalação. Para testar uma versão ainda não integrada, substitua `main` pelo nome da branch publicada.

Consulte o [guia de instalação e onboarding](../../docs/do-agent-installation.md) para o procedimento destinado à equipe.

## Requisitos

- conta GitHub corporativa membro da organização `Do-Analytics-Consulting`, com ao menos leitura no repositório privado `do-agent-platform` e SSO autorizado quando exigido;
- transporte Git da máquina autenticado com essa mesma conta para a instalação e atualização do marketplace;
- em Windows, o preflight Machine Readiness verifica Python, `uv`, Git, Node.js 18+ e `npx` antes de preparar o runtime ou instalar MCPs. Ele não altera a máquina durante a verificação.

O script declara Python 3.12 e executa o runtime em modo offline. Em uma máquina nova, prepare uma vez o cache de `PyYAML` e `jsonschema`, com autorização de rede explícita:

```powershell
& <plugin-root>\runtime\do-agent.ps1 setup
```

Antes de `setup` ou de instalar um MCP, o agente executa `runtime/do-agent.ps1 readiness check`. Se uma dependência estiver ausente ou em versão incompatível, ele apresenta o identificador, o pacote `winget` da allowlist, o motivo e os MCPs afetados. A instalação requer aprovação explícita por dependência e sempre é seguida de uma nova verificação. O escopo inicial é Windows + `winget`; sem `winget`, há orientação manual, sem download alternativo ou instalação silenciosa.

Machine Readiness não instala Power BI Desktop, extensões de IDE ou Databricks CLI, não faz login/OAuth, não grava segredos e não altera o PATH. Autenticação e perfis de serviços continuam etapas manuais e independentes.

Se o cache não estiver preparado, os demais comandos falham antes de criar ou alterar arquivos.

Use `runtime/do-agent.ps1` como entrada. O lançador procura primeiro o Python empacotado pelo Codex e aceita `DO_AGENT_PYTHON` como sobrescrita explícita.

O plugin GitHub do Codex continua útil para ler e operar repositórios, issues e PRs. A autenticação dele não deve ser presumida como credencial do transporte Git local usado por `codex plugin marketplace add`.

O runtime executa localmente, mas obtém o template, o catálogo e o preflight do repositório GitHub. O snapshot fica em cache e cada resposta registra a referência e o commit exatos.

## Comandos

```text
do_agent.py init      # pasta nova ou vazia
do_agent.py adopt     # repositório existente
do_agent.py plan      # mapeia a intenção declarada, sem alterar arquivos
do_agent.py discover  # detecta capabilities por evidências, sem alterar arquivos
do_agent.py compose   # ativa capabilities confirmadas e materializa contexto local
do_agent.py ci        # planeja ou aplica um perfil de CI confirmado no projeto
do_agent.py validate  # valida cliente, ambiente e capacidades
do_agent.py resolve   # produz agentes, skills e MCPs permitidos
do_agent.py install-mcp # planeja ou instala um MCP local aprovado
do_agent.py install-cli # planeja ou instala uma CLI Power BI aprovada
```

O bootstrap já materializa as capabilities configuradas como `active` no template e suas dependências transitivas. Tecnologias de cliente não selecionadas são omitidas do projeto; após descoberta ou intenção registrada e confirmação explícita, `compose` registra e ativa somente as capabilities escolhidas.

Os comandos `init` e `adopt` exigem `--owner`. A saída de `resolve` inclui `mcp_details` e, para Power BI, `cli_details`; consulte-os antes de pedir instalação, configuração ou autenticação. Antes de `install-mcp`, o agente executa o preflight para os requisitos declarados e somente instala runtimes-base aprovados individualmente. O runtime instala somente kits MCP locais explicitamente aprovados e pinados no catálogo; não grava credenciais, inicia OAuth nem testa conectividade remota.

### CLIs Power BI locais

`cli_details` distingue executável ausente, versão não suportada e versão pronta. Em capability `power-bi` ou `power-bi-report` ativa, `install-cli` apresenta primeiro o plano; `--approve-install` executa apenas o pacote e a versão fixados em `adapters/power-bi-cli.yaml`:

```powershell
& <plugin-root>\runtime\do-agent.ps1 install-cli --project <projeto> --confirm-client <client_id> --environment dev --tool pbi-cli
& <plugin-root>\runtime\do-agent.ps1 install-cli --project <projeto> --confirm-client <client_id> --environment dev --tool pbi-cli --approve-install pbi-cli
& <plugin-root>\runtime\do-agent.ps1 install-cli --project <projeto> --confirm-client <client_id> --environment dev --tool powerbi-desktop-bridge
& <plugin-root>\runtime\do-agent.ps1 install-cli --project <projeto> --confirm-client <client_id> --environment dev --tool powerbi-desktop-bridge --approve-install powerbi-desktop-bridge
```

`pbi-cli-tool` vem do [PyPI do projeto MinaSaad1](https://pypi.org/project/pbi-cli-tool/) por `uv tool install`; não é produto Microsoft. O [Desktop Bridge da Microsoft](https://www.npmjs.com/package/@microsoft/powerbi-desktop-bridge-cli) vem do registro npm oficial e requer Node.js 20+. O instalador não executa `pbi connect`, não altera `~/.claude` e não abre/recarrega relatórios. Após a instalação, verifica `--version`, grava somente metadados em `.ai/cli-installations.yaml` e atualiza `.ai/resolved-context.yaml`.

As 13 skills temáticas do pbi-cli foram adaptadas para Codex com IDs `pbi-cli-*`, sem copiar o instalador ou as permissões do Claude Code. `compose` copia as sete skills de modelo semântico e/ou as seis de relatório para `.agents/skills` conforme a capability confirmada; nenhuma instalação global de skill é necessária. Projetos já compostos precisam de uma nova composição com o snapshot atualizado. Se uma skill local divergir, a composição para sem sobrescrevê-la; faça a atualização com revisão da diferença.

Os sinais de tecnologia e termos de intenção são dados versionados em `adapters/project-discovery.yaml`. Em projeto novo, o runtime primeiro mapeia o objetivo declarado para capabilities candidatas e lacunas conhecidas; em projeto existente, também usa evidências dos artefatos. Agentes ou dependências `planned` são apresentados, mas nunca ativados como se estivessem prontos.

## CI por projeto

O perfil `power-bi` adiciona ao repositório do projeto um workflow de PR e checks de estrutura PBIP, parsing TMDL e varredura de segredos. O GitHub Actions executa esses checks sem IA, dados de produção ou credenciais de serviço. O parsing TMDL verifica sintaxe e metadados; não executa DAX nem consulta fontes.

Primeiro gere o plano, sem alterar arquivos:

```powershell
& <plugin-root>\runtime\do-agent.ps1 ci --project <projeto> --confirm-client <client_id> --environment dev --profile power-bi
```

Confira os destinos e o commit do snapshot no JSON retornado. Para aplicar, repita o ID em `--approve-profile power-bi` e o commit em `--expected-commit <snapshot_commit>`. O comando preserva arquivos idênticos e bloqueia todo o plano se houver arquivo divergente. Resolva esses conflitos manualmente; o comando não substitui workflows existentes.

O projeto deve permitir leitura e escrita nos destinos do perfil em `.ai/permissions.yaml`. Projetos novos local/dev recebem permissão geral; configurações existentes são preservadas e podem exigir ajuste explícito do responsável. O comando rejeita PROD. Após aplicar, revise os arquivos gerados na branch do projeto e abra uma PR para que a Action seja executada.

O perfil `fabric` usa o mesmo comando com `--profile fabric` e `--approve-profile fabric`: valida offline `.platform` v2, Notebook e DataPipeline, com testes e scan de segredos. Exige evidência `.platform`; outros tipos e metadados legados falham explicitamente. Não executa notebooks/pipelines nem acessa workspaces ou conexões Fabric.

Cobertura, limites e evidência do piloto estão em [CI por projeto](../../docs/project-ci-validation.md).

O perfil `databricks` usa `--profile databricks` e `--approve-profile databricks` e exige `databricks.yml` na raiz. Valida um subconjunto offline de bundles YAML com jobs, tarefas notebook/Python locais, includes, arquivos e dependências entre tarefas; distribui testes do validador e executa os unittest locais do projeto em `tests/test_*.py`. Requer PyYAML 6.0.3, instalado pelo workflow. Outros recursos/tarefas, overrides de recursos por target e caminhos remotos/dinâmicos falham explicitamente. Não substitui `databricks bundle validate`, não autentica nem executa jobs ou deploy.
