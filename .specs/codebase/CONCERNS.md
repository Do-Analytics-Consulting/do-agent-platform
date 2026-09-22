# Concerns

## P1 — UAT MCP ainda não está reproduzível na spec

**Evidência:** `runtime-mcp-readiness/tasks.md` mantém a tarefa de registrar
comandos, versões e estados dos quatro kits.
**Impacto:** o marco não pode ser marcado como concluído apenas por relato.
**Ação:** anexar uma UAT sanitizada antes de encerrar Runtime MCP Readiness.

## P2 — Harness de avaliações valida estrutura, não resposta de modelo

**Evidência:** `scripts/run_evaluations.py` confere presença, categoria e valor
esperado dos casos, sem executar um agente.
**Impacto:** 1.455 casos não equivalem a avaliação comportamental executada.
**Ação:** adicionar executor de cenários somente quando houver modelo/harness
determinístico aprovado; manter o corpus atual como gate estrutural.

## P2 — Diretórios de kits não rastreados afetam checagem de links

**Evidência:** `mcp-kits/` e `.mcp-kits-client-targeting/` fazem
`scripts/check_links.py` encontrar links upstream ausentes.
**Impacto:** o gate global de links falha no workspace, embora os arquivos da
plataforma estejam íntegros.
**Ação:** decidir ownership ou excluir esses diretórios do scanner; não
versioná-los por acidente.

## P3 — `STATE.md` é local por design

**Evidência:** `.gitignore` ignora `STATE.md`.
**Impacto:** decisões locais podem não acompanhar o PR.
**Ação:** copiar evidências duráveis para `validation.md` da feature antes de
marcá-la como concluída.

