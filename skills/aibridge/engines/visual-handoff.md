# Adaptive Visual Handoff Engine

Screenshots and images are **demand-driven, never automatic**.

## Two-Stage Decision
Before capturing or attaching any visual:
`IS_SCREENSHOT_REQUIRED?`
- **YES** -> Capture **only** the relevant region/diagram, crop unnecessary IDE chrome, attach with a specific visual question (`TEXT_PLUS_VISUAL`).
- **NO** -> Send text, diffs, logs, or structured context only (`TEXT_ONLY` / `TEXT_PLUS_CODE`).

## When Screenshots Are Useful
| Situation | Screenshot? |
| :--- | :--- |
| Code review | No |
| Backend debugging | No |
| Database query review | No |
| API architecture discussion | Optional (diagram only if complex) |
| UI/UX review | Yes |
| Browser rendering / layout issue | Yes |
| Diagram explanation | Yes |
| Error visible only in IDE/browser | Yes |

## Policy
Never capture or transmit screenshots merely because the capability exists.
