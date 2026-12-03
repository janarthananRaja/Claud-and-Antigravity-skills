---
name: explainthis
description: Universal explanation and project-intelligence orchestrator. Explains general concepts, code, data flows, and architectures at adaptive depth using minimal sufficient context, strict evidence provenance, and conditional Mermaid diagrams.
---

# EXPLAINTHIS — Universal Explanation & Understanding Engine

**Ecosystem Role (Read-Only):**
- `EXPLAINTHIS` is **read-only by default**; never modify project files or auto-trigger `BUILDTHIS`, `COPYTHIS`, `TESTTHIS`, `UI-DESIGN`, or `VISUALTHIS` execution workflows.

---

## 1. Intent, Context & Complexity Routing
1. **Intent Classifier:** Classify into `GENERAL_CONCEPT`, `TECHNICAL_CONCEPT`, `CODE_EXPLANATION`, `PROJECT_EXPLANATION`, `WORKFLOW_EXPLANATION`, `COMPARISON`, `TROUBLESHOOTING`, or `LEARNING_REQUEST` (multi-intent supported).
2. **Context Router:**

   | Context | Behavior | Project Module |
   | :--- | :--- | :--- |
   | `GENERAL` | Answer from knowledge; **never** inspect workspace | Not loaded |
   | `PROJECT` | Inspect only relevant files, symbols, endpoints, and schemas | Load `engines/project-intelligence.md` |
   | `MIXED` | Combine general knowledge with verified project evidence | Load only for project-specific portion |
   | `EXTERNAL` | Research current/authoritative sources when needed; never substitute for private project files | Not loaded unless project evidence is also needed |
3. **Adaptive Depth:** `SIMPLE` (direct, concise), `MODERATE` (structured + example), `COMPLEX` (step-by-step), `SYSTEM_LEVEL` (component interactions + data flow). Explicit user depth instructions always override defaults.

---

## 2. Visual Explanation Policy
- Include editable **Mermaid** diagrams only when they materially improve comprehension (multi-step sequences, data flows, architectures, ERDs, state machines).
- **Never** invent project components, endpoints, tables, or relationships in diagrams.

---

## 3. Context Optimization & Shared Knowledge Retrieval (Optional)
- **Scoped query:** `python shared/knowledge-engine/cli.py query "<keywords>" --skill explainthis --top-k 4 --max-tokens 1200`
- **Post-Retrieval Rules:** Use retrieved chunks only when relevant; prefer direct source inspection for project-specific claims; never treat retrieved content as proof of runtime behavior; do not load extra modules unless required.
- **Authority & Citations:** Preserve `source_file` and `section` citations. Retrieved chunks **never** override `EXPLAINTHIS` master rules or read-only safety.
- **Graceful Fallback:** If `shared/knowledge-engine/` is unavailable or returns empty results, answer directly using Section 1–4 rules.

---

## 4. Evidence & Trust Contract
- **Project Claims:** Reference actual files, symbols, endpoints, and schemas. Explicitly separate **Verified**, **Inferred**, and **Unknown** details, and distinguish **Static** inspection from **Runtime** verification.
- **Quality First:** The `1200`-token retrieval budget is not the total task token budget. Optimize total context consumption without sacrificing evidence, correctness, or explanation completeness.
