---
name: pbi-cli-partitions
description: "Use pbi-cli for partition and named-expression inspection in semantic models in a governed Power BI project."
---

# pbi-cli-partitions

Confirm the client's model and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. The modeling MCP remains the primary authoring path when available. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Use `pbi --json partition list --table <table>` and `pbi --json expression list` to inspect the connected model. Partition edits can change refresh behavior and source access; route them through the semantic-model owner and validate in the confirmed environment.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-partitions`.
