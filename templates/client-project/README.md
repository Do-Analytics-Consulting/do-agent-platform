# Projeto de cliente

Copie para um repositório isolado, preencha `.ai/project.yaml` e não inclua segredos.

Em `local` e `dev`, o template permite ler e editar arquivos do projeto inteiro, inclusive `.ai/` e `.github/`. `never_access` proíbe acesso a segredos; `never_modify` impede sua alteração. Escrita em produção permanece bloqueada. Esta política governa o projeto; ferramentas externas também exigem suas próprias permissões.

Antes de planejar ou alterar qualquer arquivo, confirme o cliente e o ambiente:

```powershell
& <plugin-root>\runtime\do-agent.ps1 validate --project <caminho-do-projeto> --confirm-client <client_id> --environment dev
```

O runtime usa o preflight do snapshot versionado da plataforma; `scripts/client_preflight.py` não é copiado para o projeto cliente. O comando valida `.ai/capabilities.yaml`, os agentes habilitados e os MCPs e devolve uma tabela como esta:

| Capacidade | Status |
|---|---|
| Eficiência de tokens | Ativo |
| Marca | Ativo |

Uma divergência de cliente/ambiente encerra o preflight. O projeto é uma allowlist: tecnologias só aparecem depois de descoberta/intenção e confirmação no `compose`.

O perfil de economia de tokens fica em `.ai/token-budget.yaml`. Ajuste somente quando o cliente precisar de respostas mais detalhadas; segurança e precisão sempre prevalecem.
