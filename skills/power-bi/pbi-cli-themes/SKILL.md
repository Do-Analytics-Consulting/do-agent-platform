---
name: pbi-cli-themes
description: "Use pbi-cli for PBIR theme inspection, comparison, and formatting in a governed Power BI project."
---

# pbi-cli-themes

Confirm the client's PBIP/PBIR project and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. Keep the report MCP and Desktop Bridge available for authoring and visual checks. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Use `pbi --json report get-theme` and `pbi --json report diff-theme --file <theme.json>` before applying a theme. Validate the theme JSON and check representative pages after any approved change; use `pbi format get` for targeted visual formatting.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-themes`.
