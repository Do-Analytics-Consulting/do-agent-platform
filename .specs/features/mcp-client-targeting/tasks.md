# MCP Client Targeting — tarefas

**Status:** In progress

1. **T1 — Fixar os kits com alvo Codex — concluída**
   - Atualizar os commits governados dos kits para registrarem somente Codex
     por padrão.
   - **Evidência:** `b20c7d2 chore(mcp): pin codex-targeted installers`.

2. **T2 — Cobrir modo amplo explícito — pendente**
   - Provar que a opção explícita preserva o comportamento multi-cliente do
     kit sem mudar o escopo ou a aprovação.

3. **T3 — UAT nos quatro kits — pendente**
   - Em máquina limpa, instalar com alvo Codex e registrar que configuração de
     outro cliente indisponível não bloqueia a instalação.
