# Provider Routing Engine

Selects the best external AI collaborator based on task type and available authenticated sessions.

## Provider Strengths
| Provider | Best Used For |
| :--- | :--- |
| **ChatGPT** | System architecture, security & threat-model review, product/API critique |
| **Gemini** | Broad research, documentation synthesis, multimodal/UI inspection |
| **Claude** | Deep code review, edge-case reasoning, refactoring & correctness checks |

## Selection Rules
1. Prefer a provider with an **active logged-in browser session**.
2. If the user explicitly names a provider, use that provider.
3. For **COLLABORATE** mode, route to a *second* provider when an independent second opinion is needed (e.g., ChatGPT for architecture -> Claude for code-level edge cases).
4. If a provider hits a quota/rate limit, fall back to another authenticated provider or stop and notify the user.
