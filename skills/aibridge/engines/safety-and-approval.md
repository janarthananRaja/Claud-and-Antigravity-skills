# Safety & Approval Engine

Protects user accounts, secrets, and workspace integrity during automated AI-to-AI communication.

## Hard Rules
1. **No Secrets / Credentials:** Never include API keys, passwords, JWTs, `.env` secrets, or private tokens in prompts sent to external AIs. Redact before sending.
2. **Workspace Ownership:** External AIs are advisory only. Only Antigravity edits workspace files.
3. **Auth & Anti-Bot:** Never bypass login walls, 2FA, or CAPTCHAs. If prompted, pause and ask the user to complete authentication in the browser.
4. **Quota & Rate Limits:** Respect account limits; stop cleanly if a provider throttles or blocks requests.
5. **Approval Gates:** Ask the user before sending sensitive proprietary code to a new provider if the user hasn't authorized that provider.
