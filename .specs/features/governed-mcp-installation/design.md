# Instalação governada de kits MCP — design

**Status:** In progress

## Fluxo

`resolve` informa `mcp_details`; orquestrador mostra plano; usuário aprova ID; `install-mcp` busca ref fixa, verifica procedimento, aplica configuração local e registra manifesto de instalação. Kits globais ficam em cache persistente local para que a configuração MCP não aponte para diretório temporário. `uninstall-mcp` usa manifesto e hashes para rollback seguro.

## Componentes

- `mcp/registry.yaml`: fonte, ref, kit, procedimento e artefatos permitidos.
- `plugins/do-agent/runtime/do_agent.py`: plano, aprovação, clone isolado, verificação, instalação, manifesto e rollback.
- `.ai/mcp-installations.yaml`: servidor, commit, artefatos e hashes; nenhum segredo.
- testes de runtime: aprovação, allowlist, falha atômica, redaction e rollback.

## Escopo e efeitos

O catálogo declara o escopo de cada script: `global` para Power BI/Fabric e `project` para Databricks. O runtime baixa o commit fixo do kit, mostra o plano e só então, com `--approve-install` correspondente, invoca o `.ps1` declarado. Dependências, autenticação e efeitos transitivos pertencem ao kit; o runtime não recebe ou persiste credenciais.

Não há `uninstall-mcp` nesta entrega: kits globais alteram configurações compartilhadas e não publicam procedimento reversível.

## Limites

- Fonte somente `Do-Analytics-Consulting/mcp-kits` em commit resolvido.
- Procedimento deve ser dado versionado; runtime não interpreta instrução livre do README.
- Processo externo recebe ambiente mínimo e não lê valores de configuração para relatórios.
