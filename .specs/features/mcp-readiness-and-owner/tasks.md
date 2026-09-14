# Prontidão de MCPs e owner obrigatório — tarefas

**Status:** Done

1. **T1 — Especificar catálogo MCP — concluída**
   - Adicionar schema e metadados de preparação para todos os MCPs `active`.
   - Cobrir aliases, kit/documentação, transporte, variáveis por nome e OAuth.
   - **Feito quando:** cada MCP ativo pode ser classificado sem heurística de nome.

2. **T2 — Implementar inventário e resolução detalhada — concluída**
   - Ler configurações global e por projeto de forma segura.
   - Emitir `mcp_details` no resultado de `resolve` e em `resolved-context.yaml`, preservando `mcp_servers`.
   - **Feito quando:** Databricks, Power BI e Fabric têm estados corretos e sem dados sensíveis.

3. **T3 — Integrar orientação ao agente — concluída**
   - Atualizar contrato gerado e skill de bootstrap para exigir consulta à orientação antes de propor instalação, login ou ausência.
   - **Feito quando:** um agente recebe uma instrução verificável para usar os detalhes resolvidos.

4. **T4 — Exigir e validar owner — concluída**
   - Adicionar `owner` aos caminhos `init` e `adopt`.
   - Rejeitar placeholders no bootstrap e no preflight.
   - **Feito quando:** nenhum novo `.ai/project.yaml` é gerado com `replace-me`.

5. **T5 — Documentar e testar — concluída**
   - Atualizar documentação e READMEs afetados.
   - Criar testes de aliases, estados de prontidão, redaction e owner válido/inválido.
   - Executar testes do runtime, validações da plataforma e scan de segredos.
   - **Feito quando:** todos os gates passam e a evidência é registrada.

## Evidência

- `python scripts/validate_all.py`: aprovado.
- `pytest tests/test_platform.py tests/test_client_preflight.py -q`: aprovado.
- `pytest tests/test_do_agent_runtime.py -q`: aprovado.
- `git diff --check`: aprovado.
