---
name: pbi-cli-docs
description: "Use pbi-cli for semantic-model inventory and data dictionary generation in a governed Power BI project."
---

# pbi-cli-docs

Confirm the client's model and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. The modeling MCP remains the primary authoring path when available. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Use bounded `pbi --json table list`, `pbi --json measure list`, `pbi --json relationship list`, and `pbi --json table schema <table>` to document the confirmed model. Redact sensitive names or values in deliverables and preserve provenance for generated documentation.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-docs`.
