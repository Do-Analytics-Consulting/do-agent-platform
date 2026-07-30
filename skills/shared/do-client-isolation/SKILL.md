---
name: do-client-isolation
description: Confirma e isola o contexto de cada cliente da Do Analytics. Use antes de planejar, usar ferramentas, criar handoffs ou alterar arquivos em qualquer projeto de cliente.
---

# Do Client Isolation

## Procedimento obrigatório

1. Ler `.ai/project.yaml` no repositório atual e identificar `client_id`, nome, repositório e ambiente.
2. Solicitar confirmação explícita do `client_id` e do ambiente antes de planejar ou executar trabalho.
3. Executar `python scripts/client_preflight.py --project <projeto> --confirm-client <client_id> --environment <ambiente>`.
4. Apresentar o bloco de confirmação e a matriz de capacidades gerada pelo preflight.
5. Bloquear a execução se o cliente estiver incompleto, se houver divergência de cliente ou ambiente, ou se a confirmação estiver desabilitada.
6. Tratar uma capacidade ativa como `Bloqueado` quando faltar ambiente permitido, agente habilitado, MCP registrado/habilitado ou configuração obrigatória.
7. Propagar `client_id`, ambiente, confirmação e matriz efetiva em todos os handoffs.
8. Manter arquivos, evidências, credenciais e memória separados por cliente.

## Status da matriz

- `Ativo`: contratado/configurado e com todas as dependências disponíveis.
- `Desativado`: explicitamente fora do escopo atual do cliente.
- `Planejado`: previsto, mas ainda não liberado para execução.
- `Bloqueado`: configurado como ativo, porém com dependência ou ambiente incompatível.

## Entrada

Confirmação explícita do cliente, repositório, ambiente, `.ai/project.yaml`, `.ai/capabilities.yaml`, agentes, MCPs e critérios de aceite.

## Saída

Confirmação rastreável do cliente, tabela de capacidades efetivas, bloqueios, riscos, premissas e contexto seguro para handoffs.

## Limites

Nunca inferir cliente por semelhança de nome, diretório ou conversa anterior. Não acessar outro cliente, misturar artefatos, contornar bloqueios, acessar PROD, ampliar permissões, expor segredos ou substituir aprovação humana. Precedência: segurança; cliente confirmado; ambiente; tecnologia; padrões Do; skill; decisão livre.
