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
- `uv`, que pode ser instalado pelo próprio Codex na primeira utilização, após autorização do usuário.

O script declara Python 3.12 e suas dependências em metadados próprios; o `uv` prepara e mantém esse ambiente em cache na primeira execução.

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
do_agent.py validate  # valida cliente, ambiente e capacidades
do_agent.py resolve   # produz agentes, skills e MCPs permitidos
```

O bootstrap já materializa as capabilities configuradas como `active` no template e suas dependências transitivas. Tecnologias de cliente não selecionadas são omitidas do projeto; após descoberta ou intenção registrada e confirmação explícita, `compose` registra e ativa somente as capabilities escolhidas.

Os comandos `init` e `adopt` exigem `--owner`. A saída de `resolve` também inclui `mcp_details`, com prontidão e orientação sanitizada de cada MCP; consulte-a antes de pedir instalação, configuração ou autenticação. O runtime não instala MCPs, grava credenciais, inicia OAuth nem testa conectividade remota.

Os sinais de tecnologia e termos de intenção são dados versionados em `adapters/project-discovery.yaml`. Em projeto novo, o runtime primeiro mapeia o objetivo declarado para capabilities candidatas e lacunas conhecidas; em projeto existente, também usa evidências dos artefatos. Agentes ou dependências `planned` são apresentados, mas nunca ativados como se estivessem prontos.
