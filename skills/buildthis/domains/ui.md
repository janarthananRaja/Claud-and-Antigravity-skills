# BUILDTHIS Domain: Adaptive UI Engineering

Load this module when the task impacts UI, layout, styling, or frontend components.

## 1. Constraints vs. Intent vs. Recommendation
Distinguish three inputs before designing:
1. **Existing Constraints:** What the project already uses (framework, component library, CSS tokens).
2. **User Intent:** What the user actually wants (e.g. a minor extension vs. a full visual redesign).
3. **Engineering Recommendation:** What you propose. *Reuse-first is not reuse-everything* — if the user asks for a redesign, propose a compatible direction rather than blindly preserving dated components.

## 2. Expandable UI Category Catalogue
Infer from the codebase first; surface choices only when a decision genuinely matters:
- **Platform Type:** Web, native mobile, hybrid, PWA, tablet, desktop.
- **Visual Language:** Minimal, corporate, premium, editorial, brutalist, glassmorphism, neumorphism, playful.
- **Layout Pattern:** Dashboard, kanban, wizard, split-screen, table/list, feed.
- **Navigation:** Sidebar, bottom navigation, tabs, drawer, breadcrumbs.
- **Typography & Density:** Modern, editorial, compact, expressive; compact, balanced, spacious.
- **Components & Interactions:** Forms, tables, charts, editors, maps; drag-and-drop, gestures, hover, keyboard.
- **Motion & 3D:** Static, subtle (default), expressive, immersive; CSS 3D, WebGL, Three.js (only when justified).
- **Themes & Responsiveness:** Light, dark, system, custom, presets; fixed, adaptive, mobile-first, desktop-first.

## 3. Required UI States
A UI implementation is incomplete if it only handles the happy path. Account for:
- Loading, Empty, Error, Success, Disabled, Read-only, Permission denied, Responsive overflow, Long content, and Network failure.
- Preserve keyboard navigation, contrast, semantic HTML, and `prefers-reduced-motion`.
- Client-side interaction locks (`pointer-events: none`, `disabled`) are **not** backend authorization.

## 4. UI Verification & Platform Delivery Contract
- Run frontend typecheck/build (`tsc --noEmit` or framework build).
- Separate **static/template checks** from **live browser/device verification**.
- **Desktop / Packaged Apps:** Distinguish and report separately:
  1. Application compiled
  2. Executable generated
  3. Executable launched
  4. Main window verified
  5. Native integrations verified
  6. Installer generated
  7. Installer executed
  8. Uninstaller verified
  *(Mark inapplicable steps `Not applicable`, never silently skip applicable ones.)*
