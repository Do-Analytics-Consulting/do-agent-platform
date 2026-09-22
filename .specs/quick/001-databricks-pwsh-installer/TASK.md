# Quick Task 001: Run MCP installers with PowerShell 7

**Date:** 2026-09-15
**Status:** Done

## Description

Prefer PowerShell 7 for managed MCP installers so the pinned Databricks installer can read UTF-8 scripts on Windows.

## Files Changed

- `plugins/do-agent/runtime/do_agent.py` — select `pwsh` with a Windows PowerShell fallback.
- `tests/test_do_agent_runtime.py` — cover preferred and fallback executable selection.

## Verification

- [x] Focused runtime tests pass.
- [x] Databricks installation completes in the temporary project.
