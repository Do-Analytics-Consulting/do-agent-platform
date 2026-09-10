# Do Agent

Plugin do Codex para inicializar, adotar, validar e resolver o contexto de projetos governados pela `do-agent-platform`.

## Instalação pelo GitHub

```powershell
codex plugin marketplace add Do-Analytics-Consulting/do-agent-platform --ref main
codex plugin add do-agent@do-analytics
```

Abra uma nova tarefa no Codex depois da instalação. Para testar uma versão ainda não integrada, substitua `main` pelo nome da branch publicada.

## Requisitos do piloto

- Git disponível no `PATH`;
- `uv` disponível no `PATH`.

O script declara Python 3.12 e suas dependências em metadados próprios; o `uv` prepara e mantém esse ambiente em cache na primeira execução.

Use `runtime/do-agent.ps1` como entrada. O lançador procura primeiro o Python empacotado pelo Codex e aceita `DO_AGENT_PYTHON` como sobrescrita explícita.

O runtime executa localmente, mas obtém o template, o catálogo e o preflight do repositório GitHub. O snapshot fica em cache e cada resposta registra a referência e o commit exatos.

## Comandos

```text
do_agent.py init      # pasta nova ou vazia
do_agent.py adopt     # repositório existente
do_agent.py validate  # valida cliente, ambiente e capacidades
do_agent.py resolve   # produz agentes, skills e MCPs permitidos
```
