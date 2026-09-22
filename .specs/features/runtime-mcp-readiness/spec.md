# Runtime MCP readiness

**Status:** Done

## Objetivo

Tornar o bootstrap determinístico em rede restrita e manter o contexto MCP fiel
ao estado instalado.

## Aceite

- O launcher não busca dependências no PyPI durante `plan`, `init` ou outros
  comandos normais; dependências ausentes falham antes de qualquer mutação.
- O `setup` pré-aquece todas as dependências usadas pelo runtime e pelas
  validações da plataforma (`PyYAML` e `jsonschema`); comandos normais as usam
  apenas em modo offline.
- O runtime declara essas dependências nos metadados PEP 723 do próprio script.
  `setup` e os comandos normais usam a mesma invocação `uv run --script`, de
  modo que um cache novo preparado por `setup` permita a execução offline.
- Após `install-mcp` bem-sucedido, `resolved-context.yaml` recalcula somente
  `mcp_details` a partir da configuração efetiva, sem inferir estado pelo recibo.
- `databricks-local` recebe o perfil `<client_id>-<environment>` no instalador.

## Correção de contrato descoberta na UAT (2026-09-16)

A validação em um projeto vazio confirmou que os quatro kits locais foram
instalados, registrados no Codex e iniciaram sem login. Porém,
`resolved-context.yaml` classificou parte deles como `needs-install` ou
`needs-configuration`. Esse resultado é incorreto: o runtime compara o
catálogo com nomes e variáveis diferentes dos que os instaladores realmente
emitem. Esta seção substitui qualquer interpretação de que o recibo de
instalação seja prova suficiente de prontidão.

### Requisitos de correção

- **RMR-01 — Contrato kit → catálogo.** Para cada kit local suportado, aliases,
  escopo e caminhos de configuração no catálogo devem corresponder exatamente
  à saída do instalador fixado. Não é permitido inferir equivalência por
  semelhança de nome.
- **RMR-02 — Evidência de configuração.** A configuração efetiva continua sendo
  a única fonte de estado; recibos servem apenas para auditoria. Um MCP local
  não autenticado, registrado com comando válido, é `ready`. Um MCP local com
  perfil configurado, mas cuja autenticação não foi verificada, é
  `configured-unverified`, e não `needs-install` nem `needs-configuration`.
- **RMR-03 — Configuração real por escopo.** A inspeção deve reconhecer tanto
  `.codex/config.toml` do projeto quanto a configuração global do Codex quando
  esse for o destino emitido pelo kit. O registro não exige `.mcp.json`.
- **RMR-04 — Variáveis semânticas.** Variáveis usadas apenas como marcadores
  internos não podem bloquear a prontidão se o comando e o perfil já estiverem
  presentes na configuração efetiva. Credenciais, tokens e autenticação nunca
  podem ser inferidos ou persistidos para satisfazer essa verificação.
- **RMR-05 — Regressão baseada na saída real.** A suíte deve usar fixtures da
  configuração produzida pelos quatro instaladores e comprovar o estado
  resolvido, sem mockar a função que decide a prontidão.

### Matriz mínima de compatibilidade

| MCP lógico | Registro efetivo esperado | Escopo | Estado após instalação sem login |
| --- | --- | --- | --- |
| `databricks-local` | `databricks` com `DATABRICKS_CONFIG_PROFILE=<client_id>-<environment>` | projeto (`.codex/config.toml`) | `configured-unverified` |
| `fabric-local` | `fabric-local` | global Codex | `ready` |
| `power-bi-local` | `powerbi-modeling-mcp` | global Codex | `ready` |
| `power-bi-report-local` | `powerbi-report` | global Codex | `ready` |
| `fabric-core` | URL corporativa + OAuth | remoto | `needs-configuration` |

### Aceite de regressão ponta a ponta

- Em um projeto vazio, executar `setup`, `plan/init`, composição e
  `install-mcp` autorizado para os quatro kits locais.
- `codex mcp list` deve listar os quatro registros efetivos da matriz.
- Cada servidor local deve iniciar por `stdio` sem chamar ferramentas, sem
  login e sem acesso a dados reais.
- `resolve` deve produzir exatamente os estados da matriz; nenhum dos quatro
  MCPs locais pode aparecer como `needs-install` ou `needs-configuration`.
- A UAT deve registrar comandos, versões fixadas e estados resultantes, sem
  incluir segredos, tokens ou valores de credenciais.

## Fora do escopo

- Autenticar Databricks ou Fabric automaticamente.
- Alterar perfis, tokens ou configurações de outros projetos.
