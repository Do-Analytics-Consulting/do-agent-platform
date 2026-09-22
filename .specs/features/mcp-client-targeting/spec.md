# MCP Client Targeting Specification

**Status:** In progress

## Problem

Managed MCP kits update every supported client configuration in one run. A malformed or unavailable non-Codex client can block a Codex installation.

## Goals

- Default Do Agent managed installations to Codex only.
- Keep other client registrations available through an explicit opt-in.
- Preserve project-scoped Databricks registration and global scope for the other kits.

## Out of Scope

- Repairing third-party client configuration files.
- Changing MCP server behavior, authentication, or kit source pins.

## Requirements

| ID | Requirement |
| --- | --- |
| MCPCLIENT-01 | WHEN no client is selected, the runtime SHALL install only the Codex registration. |
| MCPCLIENT-02 | WHEN broad registration is explicitly selected, the kit SHALL retain its existing multi-client behavior. |
| MCPCLIENT-03 | WHEN a non-target client configuration is malformed, a Codex-targeted installation SHALL still complete. |
| MCPCLIENT-04 | Existing scope, approval, source pinning, and authentication behavior SHALL remain unchanged. |

## Verification

- Runtime tests prove the new pinned kit commit is used.
- Each kit verifies that its default is Codex and that broad registration is explicit.
- End-to-end validation runs all four installers with Codex as the target.
