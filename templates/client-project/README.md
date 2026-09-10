# Projeto de cliente

Copie para um repositório isolado, preencha `.ai/project.yaml` e não inclua segredos.

Antes de planejar ou alterar qualquer arquivo, confirme o cliente e o ambiente:

```powershell
python scripts/client_preflight.py --project <caminho-do-projeto> --confirm-client <client_id> --environment dev
```

O comando valida `.ai/capabilities.yaml`, os agentes habilitados e os MCPs e devolve uma tabela como esta:

| Capacidade | Status |
|---|---|
| Marca | Ativo |
| Microsoft Fabric | Bloqueado |
| Databricks | Desativado |

Uma divergência de cliente/ambiente encerra o preflight. O status efetivo também considera a maturidade do catálogo: uma capability configurada como ativa aparece como `Bloqueado` enquanto agente, skill ou MCP necessário ainda estiver planejado, ausente ou desabilitado.

O perfil de economia de tokens fica em `.ai/token-budget.yaml`. Ajuste somente quando o cliente precisar de respostas mais detalhadas; segurança e precisão sempre prevalecem.
