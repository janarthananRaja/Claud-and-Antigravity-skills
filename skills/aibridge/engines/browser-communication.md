# Browser Communication Engine

Handles reliable interaction with external AI web UIs via Antigravity's `browser` subagent using existing authenticated sessions.

## 1. Pre-Flight Check
- Confirm an authenticated browser session exists for the target provider.
- If login is expired, a CAPTCHA appears, or 2FA is required: **STOP** and ask the user to sign in manually. Never bypass auth or anti-bot gates.

## 2. Prompt Delivery (One-Shot Paste)
- Open the target conversation (or start a clean thread when switching topics).
- Focus the prompt input and **paste/insert the complete prompt in one operation** (never type character-by-character).
- Attach an image **only** when `visual-handoff.md` classifies the payload as `TEXT_PLUS_VISUAL`.
- Submit/send the prompt.

## 3. Completion Detection
- **Never** copy while the response is still streaming.
- Wait until the stop/generating indicator disappears and the action bar (e.g., **Copy** / regenerate buttons) is rendered and stable.

## 4. Retrieval & Verification
- Click the response **Copy** button (or read the rendered response block if Copy is unavailable).
- Verify that the retrieved text is non-empty and complete (not truncated mid-sentence).
- Return the retrieved response verbatim to Antigravity for evaluation.
