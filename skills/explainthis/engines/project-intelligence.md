# EXPLAINTHIS Engine: Project Intelligence

Load **only** for `PROJECT` or `MIXED` (project-specific portion) queries. Read-only; never modify files or auto-trigger `BUILDTHIS`, `COPYTHIS`, `TESTTHIS`, `UI-DESIGN`, or `VISUALTHIS`.

## 1. Repository Discovery (Bounded)
- Detect stack & entry points from config files (`package.json`, `angular.json`, `pom.xml`, `pyproject.toml`, `*.csproj`)—never scan `node_modules`, `dist`, `target`, or unrelated folders.

## 2. Code Trace & API/Data Flow
- Search targeted symbols/routes (`rg` / `Select-String`), then read bounded line ranges (`<= 150` lines).
- Trace end-to-end: **UI Component/Event → Service → HTTP Endpoint → Controller/Handler → Service Logic → Repository → Database Table → Response**.
- Record validation, error paths, and response shape.

## 3. Database Intelligence
- Inspect actual `@Entity`/`@Table`/ORM models, migrations, or SQL queries to identify real table names, columns, and relationships.
- Mark any unverified layer or missing backend/DB repo as **`Unknown`**—never invent table names, columns, or endpoints.

## 4. Architecture-First Explanation Policy & Trace Table
- **Three Explanation Modes (Do Not Mix):** Separate **Architecture overview** (how the system is structured), **Execution flow** (step-by-step runtime/code trace), and **Change impact** (what changed and which flows are affected).
- **No Layer Collapsing:** Trace every available layer (UI → Frontend Service → Endpoint → Controller → Backend Service → Repository → Database) without collapsing layers into one participant. Mark untraceable layers `Unknown`.
- **Business Logic & Branches:** Explain conditionals, fallbacks, and error paths separately (e.g., as a decision flowchart). Use separate diagrams for separate workflows.
- **Static vs. Runtime:** `Static` = verified by source-code inspection; `Runtime` = confirmed by actual execution, logs, tests, or observed API behavior. Never label something `Runtime` from code reading alone; if not executed, state `Runtime: Not verified`.
- Present project-flow explanations with a verified trace table (repeat `Service` rows for Frontend Service and Backend Service where applicable):

| Layer | File & Symbol / Line | Verified / Inferred / Unknown |
| :--- | :--- | :--- |
| UI | Component & event/function | Verified (Static) |
| Frontend Service | Client service method | Verified (Static) |
| Endpoint | HTTP method & URL | Verified (Static) |
| Controller | Handler method | Verified (Static) |
| Backend Service | Business-logic method | Verified (Static) |
| Repository | Query / repository method | Verified (Static) |
| Database | Table & key columns | Verified (Static) / Unknown |

- Add editable **Mermaid** (`flowchart`, `sequenceDiagram`, `erDiagram`) only when it improves comprehension, using **only** verified nodes and edges.

---

## 5. Summary-First & Progressive Disclosure Policy
**Principle:** *Understand deeply. Explain simply. Reveal complexity only when useful.*

1. Start with a plain-language explanation of what the feature does and the business outcome before naming classes, methods, or repositories.
2. Default to **3–6 short steps** for a straightforward feature.
3. Show **only one simple business-flow diagram** by default (when a diagram adds value).
4. Omit internal methods, SQL queries, and conditional branches from the initial explanation unless necessary or explicitly requested.
5. Keep detailed evidence in a compact source-reference list; expand into sequence/architecture/decision-tree diagrams only for complex workflows or explicit requests.
6. Never sacrifice correctness or hide important risks (or static vs. runtime status) to make an answer shorter.

| Depth | Output |
| :--- | :--- |
| **Simple (default)** | What happens, why, and the result (3–6 steps + 1 simple diagram if useful) |
| **Technical** | Components, services, endpoints, and database tables |
| **Deep dive** | Complete execution path, branches, errors, and detailed diagrams |
