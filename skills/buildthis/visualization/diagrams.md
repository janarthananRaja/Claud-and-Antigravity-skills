# BUILDTHIS Visualization: Grounded Diagrams

Load this module when planning or documenting architecture, complex flows, or database schemas (per proportional planning rules in `SKILL.md`).

## 1. Core Grounding & Status Rules
**Diagrams must reflect discovered architecture and actual implementation decisions — never invented assumptions.**
Every diagram must carry an explicit status label:
- **Current:** Verified existing architecture.
- **Proposed:** Planned architecture (not yet implemented).
- **Implemented:** Code has been created.
- **Verified:** Implementation checked against actual behavior.
- **Not verified:** Insufficient evidence.

Never present a **Proposed** architecture as **Current**.

## 2. Diagram Selection

| Engineering Task | Visualization |
| :--- | :--- |
| **Database design** | ER diagram (`erDiagram`) |
| **API request lifecycle** | Sequence diagram (`sequenceDiagram`) |
| **Backend workflow** | Flowchart (`flowchart TD/LR`) |
| **System architecture** | Architecture diagram (`flowchart`) |
| **UI navigation** | User journey / screen flow |
| **UI components** | Component hierarchy |
| **Authentication** | Auth sequence & permission flow |
| **Infrastructure** | Deployment architecture |
| **Integration** | Data flow diagram |
| **Complex refactoring** | Dependency graph |
