# Collaboration Loop Engine

Controls multi-round AI-to-AI iteration without runaway back-and-forth.

## Brain Modes
- **`ANTIGRAVITY_BOTH` (Default):** Antigravity plans and executes; external AI reviews or advises.
- **`EXTERNAL_BRAIN`:** External AI (ChatGPT / Gemini / Claude) acts as the planner/architect:
  1. Antigravity sends current goal + state -> external AI returns **next implementation step** and **verification checks**.
  2. Antigravity executes the step locally and runs the requested checks.
  3. Antigravity sends back a compact `UPDATE` + `VERIFY` report and asks the external AI for the next step until done.
1. **Round 1:** Send compressed initial package -> retrieve response -> Antigravity evaluates findings.
2. **Apply Locally:** Antigravity implements accepted fixes in the workspace and runs verification (tests/typecheck).
3. **Round 2+ (Delta Only):** Send `UPDATE` + `VERIFY` with only what changed and remaining open items.

## Stop Conditions (Stop Immediately When Any Triggered)
- Acceptance criteria are met and verified.
- Iteration limit reached (default max: **3 rounds** per task unless user specifies otherwise).
- External AI repeats previous advice with no new actionable findings.
- Human architectural/product decision or approval gate is required.
- Account quota, login expiry, or CAPTCHA blocks progress.
