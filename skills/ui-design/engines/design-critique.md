# Engine 5: Design Critique

**Contract:**
- **Activates:** After generating a prototype (before approval) **or** when auditing an existing page/component for UI fixes.
- **Inputs:** Rendered UI/prototype or existing page/code, product brief/design system, and UX requirements.
- **Outputs:** Evidence-based scorecard, prioritized UI defect list (visual, hierarchy, spacing, contrast, responsiveness, states, a11y), and concrete suggested fixes (or refinement pass).
- **Must Not:** Claim browser, accessibility, or responsiveness verification unless actually performed.

## Scorecard (`PASS` | `FAIL` | `NOT VERIFIED`)
- `PASS`: Tested and meets the criterion.
- `FAIL`: Tested and does not meet the criterion (must trigger a targeted refinement pass).
- `NOT VERIFIED`: Insufficient tooling or evidence (must be disclosed explicitly; never claim as verified).

**Release Rule:** Zero unresolved `FAIL` criteria before handoff.

| Dimension | Evaluates |
| :--- | :--- |
| **Visual Identity** | Distinctive, product-specific, non-generic |
| **Hierarchy** | Primary actions & critical metrics immediately obvious |
| **Interaction** | Controls, forms, filters, and drawers actually work |
| **Completeness** | All required screens + `Loading`/`Empty`/`Error`/`Success` states |
| **Responsiveness** | Adapts cleanly across desktop, tablet, and mobile |
| **Accessibility** | Keyboard navigation, ARIA roles, focus management, labels |
