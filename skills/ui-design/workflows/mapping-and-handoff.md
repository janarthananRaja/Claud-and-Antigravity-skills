# UI-DESIGN Workflow: Visual Maps, Gates & BUILDTHIS Handoff

Load this module in **Standard** or **Deep Design** mode.

## 1. Three Mandatory Visual Maps (Before Implementation)
1. **Screen & Navigation Map:** Every screen and how users move between them (e.g. Mermaid `flowchart`).
2. **Dataflow Map:** User action → Frontend state → API request → Backend → Database → UI states (`Loading`, `Success`, `Empty`, `Error`). Explicitly label **Known** vs. **Proposed** APIs/models.
3. **Component Relationship Map:** App shell, screens, and shared reusable components.

## 2. Visual Prototype
Produce actual visual screen previews or interactive prototypes (when supported by the environment) so the user can see the application before a single implementation component is written.

## 3. Design Approval Gates
Confirm applicable gates before `BUILDTHIS` handoff:
1. **Requirement Gate:** User goals and functional requirements understood.
2. **Experience Gate:** Screen inventory, user flows, and navigation mapped.
3. **Dataflow Gate:** Data sources, known vs. proposed APIs, and UI states documented.
4. **Visual Gate:** Visual direction and design system defined.
5. **Prototype Gate:** Key screens and interactions visualized.
6. **Responsive Gate:** Mobile, tablet, and desktop behavior specified.
7. **Approval Gate:** User explicitly approves the design direction and scope.
