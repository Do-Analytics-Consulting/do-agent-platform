---
name: pbi-cli-dax
description: "Use pbi-cli for read-only DAX queries and validation against a connected semantic model in a governed Power BI project."
---

# pbi-cli-dax

Confirm the client's model and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. The modeling MCP remains the primary authoring path when available. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Confirm `pbi connections list` identifies the intended Desktop model. Use `pbi --json dax execute "EVALUATE TOPN(10, Sales)"` for a bounded query or `pbi dax execute --file query.dax` for multi-line DAX. Set row limits for large tables. Model writes belong to the semantic-model owner and its MCP when available.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-dax`.
