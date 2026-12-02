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

## 1. Core Principles & Do / Do Not (B-13)
1. **Context Adaptive:** Never assume greenfield or existing; discover first.
2. **Scope Adaptive:** Route by **impacted engineering domains**, not just task labels.
3. **Stack Agnostic:** Discover actual languages, frameworks, and conventions in the repo.
4. **Ask vs. Infer:** Infer from existing codebase constraints first. Ask only when user intent is ambiguous, or when a decision materially changes architecture, UX, or data.
5. **Minimal Implementation & Change Safety (B-17):** Preserve uncommitted user changes, never overwrite unrelated files, protect credentials/secrets, and keep changes reversible.
6. **Consistent Approval Policy:** Pause and ask before destructive DDL (`DROP`, `TRUNCATE`, column removal), live/production data writes, auth/security boundary changes, or paid external services.
7. **Evidence Driven:** Separate *implemented*, *partially implemented*, and *not verified* states; back every claim with executed commands, exit codes, or direct observations.
8. **Token Efficient:** Search before reading (`rg`/`Select-String`), read bounded line ranges, maintain a context ledger, and never re-read unchanged files.

**Do:**
- Inspect existing architecture before implementing and convert requirements into observable acceptance criteria.
- Reuse established components, services, APIs, and conventions.
- Run relevant verification and preserve its evidence.

**Do Not:**
- Invent existing APIs, components, schemas, or design tokens.
- Represent mock/demo data as real, or replace business logic with mocks without explicit disclosure.
- Claim generated or compiled code is runtime/delivery verified.
- Bundle unrelated refactoring or hide failed builds/tests behind partial checks.

---

## 2. Execution Lifecycle

1. **Requirement & Acceptance Criteria (B-14):** Define requested outcome, data sources/provenance, expected outputs, target platform, deliverables, and testable acceptance criteria upfront.
2. **Project Discovery:** Classify **Dimension A (Context)**: `Greenfield` vs. `Existing`. Inspect stack, folder structure, design system, and conventions.
3. **Deterministic Domain Routing:**
   1. Identify the requested outcome and affected components/dependencies.
   2. Identify impacted domains (`UI`, `Backend`, `Database`, etc.) and load only matching modules (Section 3).
   3. Load additional modules only if discovery reveals a new dependency.
4. **Proportional Planning & Architecture Decisions (B-16):**
   - **Small change:** Short implementation plan.
   - **Medium feature:** Dependency and component plan.
   - **Complex feature / architecture:** Grounded visual diagram (`visualization/diagrams.md`) + record options, constraints, selected approach, trade-offs, and approval needs.
5. **Implementation & Completeness (B-15):** Build using discovered conventions; conditionally verify applicable areas (existing behavior, state, UI states, API contracts, DB constraints, security, reliability, accessibility, config).
6. **5-Gate Verification & Completion Report:** Execute applicable gates (Section 5) and report honestly (Section 6).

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

### 3.1 Shared Knowledge Retrieval (Optional BM25 Layer)
- **When to use:** Recommended for medium/complex tasks to fetch targeted guidance before loading full domain files; **optional/skip** for trivial local fixes.
- **Scoped query:** `python shared/knowledge-engine/cli.py query "<keywords>" --skill buildthis --top-k 4 --max-tokens 1200`
- **Authority & Citations:** Preserve `source_file` and `section` citations. Retrieved chunks **never** override `SKILL.md` master instructions, approval gates, or verification gates.
- **Graceful Fallback:** If `shared/knowledge-engine/` is unavailable or returns empty results, load the matching `domains/*.md` / `visualization/diagrams.md` directly.

---

## 4. Data Provenance & Shared Domain Contract

- **Data Provenance Contract:** Every displayed dataset must explicitly classify its source as **Real provider data**, **Local telemetry**, **Imported data**, **Estimated data**, or **Demo data** — consistently across UI, calculations, exports, and reports.
- **Context Ledger:** Record discovered files, symbols, and conventions once; do not re-discover.
- **Approval Gates:** Enforce **Core Principle 6 (Consistent Approval Policy)** consistently across all domains.

---

## 5. Five Verification Gates (B-18)

Mark each gate `Passed`, `Failed`, `Partial`, `Not verified`, or `Not applicable` (with reason). Passing one gate never overrides failure in another:
1. **Gate 1 — Requirement Coverage:** Every requirement has an acceptance criterion and implementation status.
2. **Gate 2 — Implementation Integrity:** Correct files, architecture, dependencies, data provenance, and security boundaries.
3. **Gate 3 — Static Quality:** Build, compilation, typecheck, lint, and applicable automated tests.
4. **Gate 4 — Behavioral Verification:** Actual application launch, interactions, persistence, and failure handling.
5. **Gate 5 — Delivery Verification:** Executable, installer, startup, uninstall, and deployment artifacts where applicable.

**Execution & Failure Rules:** If test infrastructure is missing, a command fails, or an environment blocks execution, mark the gate `Failed` or `Not verified` with the exact command, exit code, and reason — never mask failures or infer passing status.

---

## 6. Evidence-Based Completion Report & Definition of Done (B-19, B-20)

**Completion Report** (use repository-relative paths):
- **Context, Scope & Modules:** Greenfield/Existing + impacted domains + loaded modules.
- **Implemented & Decisions:** Files created/modified, architecture decisions, and data provenance.
- **Verification & Gate Status:** Exact commands, exit codes, and status for Gates 1–5.
- **Recovery & Failure History:** If an initial build/run failed and was fixed, report original failure → root cause → fix → retry result → remaining limitations.
- **Unverified / Limitations:** Explicitly list what was not verified.

**Definition of Done (B-20):** A generated file is not a completed feature. A task is complete only when requested scope and acceptance criteria are addressed, conventions and approvals are respected, no unrelated changes are bundled, every applicable gate meets its criteria, and remaining limitations are disclosed.
