# Workflow

1. Validar cliente, ambiente e ownership; confirmar `client_id` explicitamente.
2. Carregar `databricks-core`: verificar CLI e perfil autenticado, apresentar todos os perfis disponíveis pro cliente escolher — nunca inferir.
3. Confirmar escopo dentro de Databricks Data Engineering ou criar handoff (ver `handoffs.yaml`).
4. Decidir mecanismo de execução pra tarefa (skill+CLI pra scaffold/DABs; MCP tool-call pra ação direta de runtime quando `databricks-local` estiver disponível) — não misturar os dois pra mesma ação de forma inconsistente entre execuções.
5. Registrar plano, riscos e premissas antes de alterar qualquer recurso.
6. Trabalhar em branch e paths permitidos (`owns_paths`/`read_only_paths` do manifest).
7. Validar bundle (`databricks bundle validate`) antes de deployar, quando aplicável.
8. Testar, documentar e coletar evidência (incluindo qual perfil/ambiente foi usado).
9. Solicitar revisão e aprovação humana para PROD ou mudança destrutiva.
