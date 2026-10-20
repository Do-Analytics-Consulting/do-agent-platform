---
name: pbi-cli-custom-visuals
description: "Use pbi-cli for custom visual development and importing .pbiviz into PBIR reports in a governed Power BI project."
---

# pbi-cli-custom-visuals

Confirm the client's PBIP/PBIR project and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. Keep the report MCP and Desktop Bridge available for authoring and visual checks. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

For a custom visual request, inspect existing PBIR visuals and the project's Node tooling before creating a new visual. Use `pbi visual list-custom` to inspect registered packages and `pbi visual import-custom <file.pbiviz>` only after validating the package and intended replacement. Any npm dependency installation follows the project's package governance; the upstream Claude allowlist is not an authorization.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-custom-visuals`.
