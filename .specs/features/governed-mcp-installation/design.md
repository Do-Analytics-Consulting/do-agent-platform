# Instalação governada de kits MCP — design

**Status:** Blocked — depende de contrato no `mcp-kits`

## Fluxo

`resolve` informa `mcp_details`; orquestrador mostra plano; usuário aprova ID; `install-mcp` busca ref fixa, verifica procedimento, aplica configuração local e registra manifesto de instalação. `uninstall-mcp` usa manifesto e hashes para rollback seguro.

## Componentes

- `mcp/registry.yaml`: fonte, ref, kit, procedimento e artefatos permitidos.
- `plugins/do-agent/runtime/do_agent.py`: plano, aprovação, clone isolado, verificação, instalação, manifesto e rollback.
- `.ai/mcp-installations.yaml`: servidor, commit, artefatos e hashes; nenhum segredo.
- testes de runtime: aprovação, allowlist, falha atômica, redaction e rollback.

## Contrato mínimo a publicar no mcp-kits

Cada kit instalável deve trazer um manifesto, por exemplo `do-agent.install.yaml`, com entrypoint não interativo, artefatos exatos e hashes esperados. O entrypoint deve operar apenas abaixo da raiz do projeto, receber a pasta de destino explicitamente e não pode abrir login, instalar software de sistema, alterar configuração global nem baixar dependências ou repositórios não fixados.

Sem esse contrato, o runtime não executará scripts `.ps1` existentes: eles são documentação para instalação humana, não uma API segura para o orquestrador.

## Limites

- Fonte somente `Do-Analytics-Consulting/mcp-kits` em commit resolvido.
- Procedimento deve ser dado versionado; runtime não interpreta instrução livre do README.
- Processo externo recebe ambiente mínimo e não lê valores de configuração para relatórios.
