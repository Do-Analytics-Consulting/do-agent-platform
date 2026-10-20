---
name: pbi-cli-pages
description: "Use pbi-cli for PBIR page and bookmark inspection and editing in a governed Power BI project."
---

# pbi-cli-pages

Confirm the client's PBIP/PBIR project and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. Keep the report MCP and Desktop Bridge available for authoring and visual checks. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Use `pbi report list-pages` and `pbi report get-page <page-id>` before editing. For requested additions, consult `pbi report add-page --help`; validate page order and PBIR references afterward. Deletion requires checking dependent visuals and bookmarks.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-pages`.
