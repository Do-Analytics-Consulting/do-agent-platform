---
name: pbi-cli-deployment
description: "Use pbi-cli for TMDL export, diff, and governed model deployment planning in a governed Power BI project."
---

# pbi-cli-deployment

Confirm the client's model and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. The modeling MCP remains the primary authoring path when available. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Use `pbi database export-tmdl <directory>` and `pbi --json database diff-tmdl <before> <after>` to inspect a model change. Import, refresh, transaction commit, and any remote deployment require the project's environment and approval gates; never target PROD directly.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-deployment`.
