---
name: pbi-cli-modeling
description: "Use pbi-cli for semantic-model table, measure, relationship, and hierarchy inspection in a governed Power BI project."
---

# pbi-cli-modeling

Confirm the client's model and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. The modeling MCP remains the primary authoring path when available. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Use `pbi --json table list`, `pbi --json measure list`, and `pbi --json relationship list` to inspect the connected model. For mutations, follow the semantic-model agent's ownership and prefer the modeling MCP when available. Requery the exact object after a change.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-modeling`.
