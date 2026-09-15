# Quick Task 001: Run MCP installers with PowerShell 7

**Date:** 2026-09-15
**Status:** In Progress

## Description

Prefer PowerShell 7 for managed MCP installers so the pinned Databricks installer can read UTF-8 scripts on Windows.

## Files Changed

- `plugins/do-agent/runtime/do_agent.py` — select `pwsh` with a Windows PowerShell fallback.
- `tests/test_do_agent_runtime.py` — cover preferred and fallback executable selection.

## Verification

- [ ] Focused runtime tests pass.
- [ ] Databricks installation completes in the temporary project.
