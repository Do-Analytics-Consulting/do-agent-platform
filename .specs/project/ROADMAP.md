# Roadmap

**Marco atual:** Prontidão MCP ponta a ponta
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

### Runtime MCP readiness — IN PROGRESS

- Alinhar aliases, escopos e evidências do catálogo às saídas reais dos kits
  Databricks, Fabric Local, Power BI Modeling e Power BI Report.
- Diferenciar `ready` de `configured-unverified` para perfis locais que ainda
  não realizaram autenticação.
- Cobrir o contrato com fixtures das configurações efetivamente emitidas,
  evitando mocks da decisão de prontidão.
- Executar uma UAT limpa e controlada em projeto vazio, incluindo lista do
  Codex, inicialização `stdio` e `resolve`.

**Critério de conclusão:** a matriz de compatibilidade em
`features/runtime-mcp-readiness/spec.md` passa integralmente. Um recibo de
instalação, isoladamente, não fecha o marco.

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
