---
name: pbi-cli-visuals
description: "Use pbi-cli for PBIR visual inventory, binding, and scoped updates in a governed Power BI project."
---

# pbi-cli-visuals

Confirm the client's PBIP/PBIR project and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. Keep the report MCP and Desktop Bridge available for authoring and visual checks. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Use `pbi --json visual list --page <page-id>` and `pbi visual get <visual-id> --page <page-id>` before editing. Consult `pbi visual add --help` and `pbi visual bind --help` for exact roles. Validate PBIR and inspect a Desktop screenshot after binding or layout changes; avoid broad bulk deletes.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-visuals`.
