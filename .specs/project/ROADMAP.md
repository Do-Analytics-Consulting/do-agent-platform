# Roadmap

**Marco atual:** MCP Client Targeting
**Status:** IN PROGRESS

---

## Prontidão MCP ponta a ponta

**Objetivo:** um usuário em uma máquina limpa consegue compor um projeto,
autorizar os kits necessários e receber um contexto resolvido que reflita a
configuração que o Codex realmente usa — sem depender de recibos, login ou
dado de cliente.

**Saída do marco:** os quatro MCPs locais instalados pelo fluxo governado são
identificados corretamente no `resolved-context.yaml`; autenticação remota
permanece explícita e separada.

### Runtime MCP readiness — COMPLETE

- Alinhar aliases, escopos e evidências do catálogo às saídas reais dos kits
  Databricks, Fabric Local, Power BI Modeling e Power BI Report.
- Diferenciar `ready` de `configured-unverified` para perfis locais que ainda
  não realizaram autenticação.
- Cobrir o contrato com fixtures das configurações efetivamente emitidas,
  evitando mocks da decisão de prontidão.
- UAT sanitizada confirmou os quatro processos `stdio`, os registros efetivos
  e o estado resolvido do Databricks.

**Concluído:** a matriz de compatibilidade em
`features/runtime-mcp-readiness/spec.md` passou; a evidência está em
`features/runtime-mcp-readiness/validation.md`.

---

## MCP Client Targeting

**Objetivo:** instalar por padrão somente o registro Codex, preservando o
modo amplo como opção explícita.

### MCP Client Targeting — IN PROGRESS

- Validar o modo amplo explícito nos kits pinados.
- Executar a UAT Codex-only nos quatro instaladores, incluindo um cliente
  não-Codex indisponível.

**Critério de conclusão:** os requisitos em
`features/mcp-client-targeting/spec.md` passam integralmente.

---

## Capability Database Engineering

**Status:** PLANNED

**Objetivo:** tornar SQL Server e PostgreSQL utilizáveis pelo fluxo governado,
reaproveitando as skills de banco existentes. Detalhes e aceite em
`../features/database-engineering-capability/spec.md`.

---

## Considerações futuras

- Manter autenticação Databricks e Fabric Core como ação explícita do usuário,
  por perfil/cliente, sem automatizar tokens ou login.
