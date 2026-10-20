---
name: pbi-cli-diagnostics
description: "Use pbi-cli for Power BI model diagnostics and bounded traces in a governed Power BI project."
---

# pbi-cli-diagnostics

Confirm the client's model and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. The modeling MCP remains the primary authoring path when available. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Inspect connection and version first. Use `pbi --json model stats` for a compact model summary and `pbi trace start`, `pbi trace fetch`, `pbi trace stop` only when a trace is needed. Limit trace duration and avoid exposing sensitive query values.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-diagnostics`.
