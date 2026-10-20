---
name: pbi-cli-report
description: "Use pbi-cli for PBIR report structure, validation, and local preview in a governed Power BI project."
---

# pbi-cli-report

Confirm the client's PBIP/PBIR project and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. Keep the report MCP and Desktop Bridge available for authoring and visual checks. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Use `pbi --json report info` and `pbi --json report validate` for compact local checks. For a new report, inspect `pbi report create --help` and the project's dataset reference before scaffolding. Save the open Desktop project before reload and verify rendered output with Desktop Bridge.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-report`.
