---
name: do-spec-driven
description: Project and feature planning with 4 adaptive phases - Specify, Design, Tasks, Execute. Auto-sizes depth by complexity. Creates atomic tasks with verification criteria, atomic git commits, requirement traceability, and persistent memory across sessions. Stack-agnostic. Use when (1) Starting new projects (initialize vision, goals, roadmap), (2) Working with existing codebases (map stack, architecture, conventions), (3) Planning features (requirements, design, task breakdown), (4) Implementing with verification and atomic commits, (5) Quick ad-hoc tasks (bug fixes, config changes), (6) Tracking decisions/blockers/deferred ideas across sessions, (7) Pausing/resuming work.
---

# Do Spec-Driven Development

Plan and implement projects with precision. Granular tasks. Clear dependencies. Right tools. Zero ceremony.

```
┌──────────┐   ┌──────────┐   ┌─────────┐   ┌─────────┐
│ SPECIFY  │ → │  DESIGN  │ → │  TASKS  │ → │ EXECUTE │
└──────────┘   └──────────┘   └─────────┘   └─────────┘
   required      optional*      optional*     required

* Agent auto-skips when scope doesn't need it
```

## Auto-Sizing: The Core Principle

**The complexity determines the depth, not a fixed pipeline.** Before starting any feature, assess its scope and apply only what's needed:

| Scope       | What                     | Specify                                                 | Design                                          | Tasks                         | Execute                                               |
| ----------- | ------------------------ | ------------------------------------------------------- | ------------------------------------------------ | ------------------------------ | ------------------------------------------------------ |
| **Small**   | ≤3 files, one sentence   | **Quick mode** — skip pipeline entirely                 | -                                                | -                              | -                                                       |
| **Medium**  | Clear feature, <10 tasks | Spec (brief)                                            | Skip — design inline                             | Skip — tasks implicit          | Implement + verify                                     |
| **Large**   | Multi-component feature  | Full spec + requirement IDs                             | Architecture + components                        | Full breakdown + dependencies  | Implement + verify per task                             |
| **Complex** | Ambiguity, new domain    | Full spec + [discuss gray areas](references/discuss.md) | [Research](references/design.md) + architecture  | Breakdown + parallel plan       | Implement + [interactive UAT](references/validate.md)   |

**Rules:**

- **Specify and Execute are always required** — you always need to know WHAT and DO it
- **Design is skipped** when the change is straightforward (no architectural decisions, no new patterns)
- **Tasks is skipped** when there are ≤3 obvious steps (they become implicit in Execute)
- **Discuss is triggered within Specify** only when the agent detects ambiguous gray areas that need user input
- **Interactive UAT is triggered within Execute** only for user-facing features with complex behavior
- **Quick mode** is the express lane — for bug fixes, config changes, and small tweaks

**Safety valve:** Even when Tasks is skipped, Execute ALWAYS starts by listing atomic steps inline (see [implement.md](references/implement.md)). If that listing reveals >5 steps or complex dependencies, STOP and create a formal `tasks.md` — the Tasks phase was wrongly skipped.

## Project Structure

```
.specs/
├── project/
│   ├── PROJECT.md      # Vision & goals
│   ├── ROADMAP.md      # Features & milestones
│   └── STATE.md        # Memory: decisions, blockers, lessons, todos, deferred ideas
├── codebase/           # Brownfield analysis (existing projects)
│   ├── STACK.md
│   ├── ARCHITECTURE.md
│   ├── CONVENTIONS.md
│   ├── STRUCTURE.md
│   ├── TESTING.md
│   ├── INTEGRATIONS.md
│   └── CONCERNS.md
├── features/           # Feature specifications
│   └── [feature]/
│       ├── spec.md     # Requirements with traceable IDs
│       ├── context.md  # User decisions for gray areas (only when discuss is triggered)
│       ├── design.md   # Architecture & components (only for Large/Complex)
│       └── tasks.md    # Atomic tasks with verification (only for Large/Complex)
└── quick/              # Ad-hoc tasks (quick mode)
    └── NNN-slug/
        ├── TASK.md
        └── SUMMARY.md
```

## Workflow

**New project:**

1. Initialize project → PROJECT.md + ROADMAP.md
2. For each feature → Specify → (Design) → (Tasks) → Execute (depth auto-sized)

**Existing codebase:**

1. Map codebase → 7 brownfield docs
2. Initialize project → PROJECT.md + ROADMAP.md
3. For each feature → same adaptive workflow

**Quick mode:** Describe → Implement → Verify → Commit (for ≤3 files, one-sentence scope)

## Context Loading Strategy

**Base load (~15k tokens):** PROJECT.md (if exists), ROADMAP.md (when planning/working on features), STATE.md (persistent memory).

**On-demand load:** Codebase docs (when working in existing project), CONCERNS.md (when planning features that touch flagged areas), TESTING.md (when creating/executing tasks), spec.md/context.md/design.md/tasks.md (when working on the specific feature).

**Never load simultaneously:** Multiple feature specs, multiple architecture docs, archived documents.

**Target:** <40k tokens total context. **Reserve:** 160k+ tokens for work, reasoning, outputs.

## Sub-Agent Delegation

Use sub-agents to keep the main context window lean and enable parallel execution. The orchestrating agent plans and coordinates; sub-agents do the heavy lifting.

| Activity | Delegate? | Why |
|---|---|---|
| Research (design phase, brownfield mapping) | Yes | Research output is large; only the summary matters to the main context |
| Implementing a task | Yes | File reads, edits, test output consume context; only the result matters |
| Parallel `[P]` tasks | Yes (one per task) | The only way to actually run tasks in parallel |
| Sequential tasks with no `[P]` | Yes | Keeps implementation artifacts out of the main context |
| Planning, task creation, validation reports | No | These require the full accumulated context to be coherent |
| Quick mode tasks | No | Too small to justify the overhead |

Each sub-agent receives: the task definition (What, Where, Depends on, Reuses, Done when, Tests, Gate), relevant coding principles/conventions, TESTING.md if it exists, any spec/design context the task references. It does NOT receive: other tasks' definitions, accumulated chat history, other tasks' validation reports, or STATE.md (unless the task explicitly references a decision/blocker). It reports back: Status (Complete/Blocked/Partial), files changed, gate check result, deviation markers, issues encountered.

## Commands

**Project-level:**
| Trigger Pattern | Reference |
|----------------|-----------|
| Initialize project, setup project | [project-init.md](references/project-init.md) |
| Create roadmap, plan features | [roadmap.md](references/roadmap.md) |
| Map codebase, analyze existing code | [brownfield-mapping.md](references/brownfield-mapping.md) |
| Document concerns, find tech debt | [concerns.md](references/concerns.md) |
| Record decision, log blocker, add todo | [state-management.md](references/state-management.md) |
| Pause work, end session | [session-handoff.md](references/session-handoff.md) |
| Resume work, continue | [session-handoff.md](references/session-handoff.md) |

**Feature-level (auto-sized):**
| Trigger Pattern | Reference |
|----------------|-----------|
| Specify feature, define requirements | [specify.md](references/specify.md) |
| Discuss feature, capture context | [discuss.md](references/discuss.md) |
| Design feature, architecture | [design.md](references/design.md) |
| Break into tasks, create tasks | [tasks.md](references/tasks.md) |
| Implement task, build, execute | [implement.md](references/implement.md) |
| Validate, verify, test, UAT | [validate.md](references/validate.md) |
| Quick fix, quick task, small change | [quick-mode.md](references/quick-mode.md) |

## Knowledge Verification Chain

When researching, designing, or making any technical decision, follow this chain in strict order — never skip steps:

```
1. Codebase → existing code, conventions, patterns already in use
2. Project docs → README, docs/, inline comments, .specs/codebase/
3. Context7 MCP (or equivalent) → resolve library ID, query current API/patterns
4. Web search → official docs, reputable sources, community patterns
5. Flag as uncertain → "I'm not certain about X — here's my reasoning, but verify"
```

**NEVER assume or fabricate.** If you cannot find an answer, say so. Inventing APIs, patterns, or behaviors causes cascading failures across design → tasks → implementation. Uncertainty is always preferable to fabrication — consistent com a regra de menor privilégio e recusa explícita já central na plataforma Do.

## Entrada

Objetivo do projeto/feature, contexto do cliente, codebase existente (se houver), critérios de aceite.

## Saída

`.specs/` com PROJECT.md/ROADMAP.md/STATE.md, spec/design/tasks por feature, commits atômicos (Conventional Commits), evidência de verificação por task.

## Limites

Atuar apenas em planejamento e execução rastreável de projeto/feature. Não fabricar API ou padrão sem fonte verificada (ver Knowledge Verification Chain). Não acessar PROD, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

Vendorizado de [Tech Lead's Club — tlc-spec-driven](https://github.com/tech-leads-club) v2.0.0, autor [Felipe Rodrigues](https://github.com/felipfr), licença CC-BY-4.0. Conteúdo técnico preservado; adaptado ao formato de skill da Do (frontmatter, seções Entrada/Saída/Limites). Referências completas em `references/`.
