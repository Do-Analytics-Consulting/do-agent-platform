---
name: pbi-cli-security
description: "Use pbi-cli for semantic-model roles, perspectives, and RLS inspection in a governed Power BI project."
---

# pbi-cli-security

Confirm the client's model and environment; inspect `.ai/resolved-context.yaml` and use this skill only when `pbi-cli` is `ready`. The modeling MCP remains the primary authoring path when available. If the CLI is missing, follow the Do Agent `install-cli` plan; never run `pbi-cli skills install`, which targets Claude Code.

Use `pbi --json security-role list` and `pbi --json perspective list` to inspect the confirmed model. Changes to roles, filters, or perspectives require the semantic-model owner's authorization and test evidence for each affected identity; do not expose member lists or bypass RLS.

Use `pbi <group> --help` for version-specific options. Source: [MinaSaad1/pbi-cli](https://github.com/MinaSaad1/pbi-cli), adapted for Codex and Do governance from the 3.12.0 skill topic `power-bi-security`.
