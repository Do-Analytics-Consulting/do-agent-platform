---
name: pbi-cli-filters
description: "Use pbi-cli for PBIR page and visual filter inspection and editing in a governed Power BI project."
---

# pbi-cli-filters

Confirm the client's PBIP/PBIR project and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. Keep the report MCP and Desktop Bridge available for authoring and visual checks. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Inspect existing filters with `pbi filters list` before changing them. Use `pbi filters --help` for exact categorical, Top N, and relative-date syntax. Make scoped edits, validate PBIR, then verify the rendered page in Desktop; batch changes only after the report is saved.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-filters`.
