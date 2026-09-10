---
name: do-agent-bootstrap
description: Inicializa, adota, valida ou prepara a execução de projetos governados pela do-agent-platform. Use quando o usuário pedir para criar ou adotar um projeto com Do Agent, ou quando o projeto já contiver `.ai/` da Do Analytics.
---

# Do Agent Bootstrap

Use o runtime incluído neste plugin para obter a plataforma do GitHub e aplicar sua governança no projeto atual. O lançador está em `../../runtime/do-agent.ps1`, relativo a este arquivo.

Antes de chamar o lançador, verifique se `uv` está disponível. Se não estiver, explique que ele é uma dependência local do piloto e peça autorização para o Codex instalá-lo; nunca instale software silenciosamente. Retome o bootstrap somente depois de confirmar a instalação.

## Projeto novo ou existente

- Use `init` somente para diretório inexistente ou vazio.
- Use `adopt` para repositório existente.
- Antes de executar, obtenha `client_id`, nome do cliente e ambiente (`local`, `dev`, `hml` ou `prod`). Exija confirmação explícita do `client_id`.
- Informe ao usuário os arquivos propostos. A execução cria `.ai/` e cria `AGENTS.md` somente quando ele não existe; nunca substitui `.ai/` ou `AGENTS.md` existentes.

```powershell
& <plugin-root>\runtime\do-agent.ps1 init --project <projeto> --client-id <cliente> --display-name <nome> --environment dev --confirm-client <cliente>
```

Troque `init` por `adopt` para um repositório existente.

## Trabalho em projeto governado

Antes de planejar, usar ferramentas ou editar:

1. Leia `.ai/project.yaml` e `.ai/capabilities.yaml`.
2. Identifique a capability configurada que corresponde à tarefa. Não habilite capabilities por inferência; se houver ambiguidade, peça ao usuário que escolha.
3. Execute `validate` com o cliente e ambiente confirmados.
4. Execute `resolve`, passando cada capability selecionada com `--capability`.
5. Use somente os agentes, skills e MCPs retornados. Aplique a precedência e as permissões referenciadas em `.ai/`.

```powershell
& <plugin-root>\runtime\do-agent.ps1 resolve --project <projeto> --confirm-client <cliente> --environment dev --capability <id> --task "<tarefa>"
```

O resultado deve registrar `repository`, `ref` e `commit`. Não substitua a origem remota por um checkout local. Falhas de download, validação ou autorização bloqueiam a execução; não contorne o runtime.
