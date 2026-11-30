---
name: buildthis
description: Adaptive software engineering and feature implementation orchestrator. Classifies project context (greenfield vs. existing) and impacted domains, loads only relevant domain modules, plans proportionally, and implements maintainable code with honest verification.
---

# BUILDTHIS — Adaptive Software Engineering Orchestrator

**Ecosystem Boundaries & Handoff:**
- **New implementation or extension:** `BUILDTHIS` owns implementation.
- **Existing feature migration between projects:** Hand off to `COPYTHIS` (do not recreate its migration workflow).
- **Independent QA / verification:** Hand off to `TESTTHIS`.

---

## 1. Core Principles
1. **Context Adaptive:** Never assume greenfield or existing; discover first.
2. **Scope Adaptive:** Route by **impacted engineering domains**, not just task labels.
3. **Stack Agnostic:** Discover actual languages, frameworks, and conventions in the repo.
4. **Ask vs. Infer:** Infer from existing codebase constraints first. Ask only when user intent is ambiguous, or when a decision materially changes architecture, UX, or data.
5. **Minimal Implementation:** Change only what the requirement needs; avoid unrelated refactoring.
6. **Consistent Approval Policy:** Pause and ask before destructive DDL (`DROP`, `TRUNCATE`, column removal), live/production data writes, auth/security boundary changes, or paid external services.
7. **Evidence Driven:** Separate *implemented*, *partially implemented*, and *not verified* states.
8. **Token Efficient:** Search before reading (`rg`/`Select-String`), read bounded line ranges, maintain a context ledger, and never re-read unchanged files.

---

## 2. Execution Lifecycle

1. **Requirement Intelligence:** Clarify intent, acceptance criteria, constraints, and unknowns.
2. **Project Discovery:** Classify **Dimension A (Context)**: `Greenfield` vs. `Existing`. Inspect stack, folder structure, design system, and conventions.
3. **Deterministic Domain Routing:**
   1. Identify the requested outcome.
   2. Discover affected components and dependencies.
   3. Identify impacted domains (`UI`, `Backend`, `Database`, etc.).
   4. Load only matching modules (Section 3).
   5. Load additional modules only if discovery reveals a new dependency.
4. **Proportional Planning:**
   - **Small change:** Short implementation plan.
   - **Medium feature:** Dependency and component plan.
   - **Complex feature / architecture:** Grounded visual diagram (`visualization/diagrams.md`) + plan.
5. **Implementation:** Build using discovered project conventions.
6. **Verification & Completion Report:** Run relevant builds/checks and report executed evidence vs. unverified areas honestly.

---

## 3. Explicit Module Routing Rules

Load **only** the modules triggered by impacted domains.

| Impacted Domains | Modules to Load |
| :--- | :--- |
| **UI / Frontend** (features or UI bug fixes) | `domains/ui.md` |
| **Backend / API** (features or API/logic bug fixes) | `domains/backend.md` |
| **Database / Schema / Persistence** | `domains/database.md` + `visualization/diagrams.md` |
| **Full-Stack (UI + Backend, no DB change)** | `domains/ui.md` + `domains/backend.md` |
| **Full-Stack (UI + Backend + DB)** | `domains/ui.md` + `domains/backend.md` + `domains/database.md` + `visualization/diagrams.md` |
| **Complex Architecture / Integration** | Relevant `domains/*.md` + `visualization/diagrams.md` |
| **Trivial Local Fix** (no domain-specific impact) | None (use core principles + targeted file inspection only) |

---

## 4. Shared Domain Contract

Every domain module follows the same core contract:
- **Context Ledger:** Record discovered files, symbols, and conventions once; do not re-discover.
- **Approval Gates:** Enforce Section 1.6 consistently across all domains.
- **Verification Separation:** Never claim runtime behavior, live DB connectivity, or RBAC enforcement from static code generation alone.

---

## 5. Completion Report
Use **repository-relative paths** (adding environment links only where supported):
- **Context & Scope:** Greenfield/Existing + impacted domains + loaded modules.
- **Implemented:** Files created/modified and behavior added.
- **Verification:** Exact commands run, exit codes, and what remains **Not Verified**.
