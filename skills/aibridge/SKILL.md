---
name: aibridge
description: Autonomous AI-to-AI Communication & Collaboration Engine. Connects Antigravity with external AI assistants (ChatGPT, Gemini, Claude) through existing authenticated browser sessions for automated prompt delivery, response retrieval, contextual review, and iterative collaboration.
---

# AIBRIDGE — Autonomous AI-to-AI Communication & Collaboration Engine

**Core Principle:** *AI talks to AI. Humans define the goal.*
**Brain & Execution Model (User-Controlled):**
- **`ANTIGRAVITY_BOTH` (Default):** Antigravity is both the **brain (planner)** and **executor**, consulting ChatGPT/Gemini/Claude for review, second opinions, or research.
- **`EXTERNAL_BRAIN`:** When the user designates ChatGPT, Gemini, or Claude as the **brain**, that external AI plans *what to implement next* and *what to verify next*; Antigravity executes those instructions in the workspace, reports compact results back, and requests the next step.
- **Workspace Safety:** Regardless of who is the brain, **only Antigravity** modifies workspace files directly.

---

## 1. Operating Modes

| Mode | Purpose |
| :--- | :--- |
| **ASK** | Send a focused question and retrieve the response. |
| **REVIEW** | Send diffs, code excerpts, or architecture for independent review. |
| **COLLABORATE** | Run controlled multi-round AI-to-AI discussion until consensus or stop gate. |
| **AUTONOMOUS** | Continue an approved workflow without manual copy-pasting. |
| **VISUAL** | Exchange cropped screenshots, UI captures, or diagrams on demand. |
| **HANDOFF** | Transfer a scoped task and compact context to another AI. |

---

## 2. Standard Execution Flow

1. **Audit Capabilities First:** Verify available `browser` subagent access, authenticated session state, and clipboard/image upload support before starting.
2. **Classify Payload (`engines/visual-handoff.md`):**
   - Default = `TEXT_ONLY` or `TEXT_PLUS_CODE`.
   - Use `TEXT_PLUS_VISUAL` **only** when visual evidence materially contributes to solving the task.
3. **Compress Context (`engines/context-compression.md`):**
   - Build a compact, structured package (objective, diffs/excerpts, evidence, constraints, exact questions).
   - Never dump full conversation history or repeat already-sent context.
4. **Select Provider (`engines/provider-routing.md`):**
   - Choose ChatGPT, Gemini, or Claude based on task fit and active logged-in browser session.
5. **Execute Browser Round-Trip (`engines/browser-communication.md`):**
   - Open existing authenticated conversation -> paste full prompt in one operation -> send -> wait for generation completion -> click Copy / retrieve full response -> return to Antigravity.
6. **Evaluate & Iterate (`engines/collaboration-loop.md`):**
   - Antigravity evaluates feedback, applies verified fixes locally, and either stops or sends delta-only follow-up (`UPDATE` / `VERIFY`).
7. **Enforce Safety & Stop Gates (`engines/safety-and-approval.md`):**
   - Stop immediately on login expiry, CAPTCHA, usage/quota limit, iteration cap, or approval gate.

---

## 3. On-Demand Engine Modules

- `engines/browser-communication.md` — Open, paste, send, wait-for-completion, copy & verify.
- `engines/provider-routing.md` — ChatGPT, Gemini, Claude selection rules.
- `engines/context-compression.md` — Token-efficient delta protocol & structured prompts.
- `engines/collaboration-loop.md` — Multi-round convergence & stop criteria.
- `engines/visual-handoff.md` — Demand-driven screenshots, cropping, and image attachments.
- `engines/safety-and-approval.md` — Auth, privacy, CAPTCHA/limit handling, and approval gates.
