# Context Compression Engine

Prevents quota burn and context bloat by enforcing a compact, structured communication protocol.

## Payload Types
- `TEXT_ONLY` *(Default)* — Objective, constraints, structured questions.
- `TEXT_PLUS_CODE` — Compact diffs, relevant log lines, or minimal code excerpts.
- `TEXT_PLUS_VISUAL` — Cropped screenshot/diagram + concise question (only when demand-driven).

## Initial Handoff Template
```text
TASK: <ARCHITECTURE_REVIEW | CODE_REVIEW | DEBUGGING | UI_REVIEW>
PROJECT: <project-name>
CHANGES:
- <bullet 1>
- <bullet 2>
EVIDENCE:
- <tests / build / probe results>
QUESTION: <exact question(s)>
OUTPUT:
1. <required section 1>
2. <required section 2>
NO_REPEATING_CONTEXT: TRUE
```

## Follow-Up (Delta-Only) Template
```text
UPDATE: <what changed since last round>
VERIFY: <specific question on the delta>
```

## Optimization Rules
- Send **diffs** instead of full source files.
- Send **only relevant log lines**, never full build logs.
- **Never** repeat previously supplied context unless the thread was reset.
- Request **structured, concise** responses.
