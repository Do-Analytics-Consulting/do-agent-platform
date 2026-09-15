# Quick Task 001: Summary

**Date:** 2026-09-15
**Status:** Done

## Result

The runtime now prefers `pwsh` for all managed MCP installers and falls back to `powershell` only when PowerShell 7 is unavailable. This lets the pinned Databricks AI Dev Kit parse its UTF-8 installer correctly on Windows.

## Evidence

- Focused runtime tests: 4 passed.
- Runtime test file and Ruff check: passed.
- End-to-end Databricks installation: passed in `do-agent-e2e-data-20260915` with the `DEFAULT` profile and a project-scoped receipt.

## Commit

`fix(runtime): prefer pwsh for MCP installers`
