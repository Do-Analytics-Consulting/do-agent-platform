# Instalação governada de kits MCP — tarefas

**Status:** In progress

1. **T1 — Descobrir contrato do mcp-kits**
   - Concluída: Databricks é por projeto; Power BI e Fabric são globais.
2. **T2 — Modelar catálogo e plano**
   - Concluída: catálogo declara fonte, commit, entrypoint e escopo.
3. **T3 — Implementar instalação e rollback**
   - Concluída para instalação: aprovação, download fixado, execução e recibo sem segredos.
   - Rollback global permanece fora desta entrega: o kit não declara operação reversível.
4. **T4 — Testar e documentar**
   - Concluída: planos por escopo, gate de aprovação, recibo e metadata do catálogo cobertos.
