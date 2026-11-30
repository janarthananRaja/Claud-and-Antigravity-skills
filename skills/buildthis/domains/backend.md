# BUILDTHIS Domain: Backend & API Engineering

Load this module when the task impacts APIs, services, business logic, async workflows, or server-side auth.

## 1. Discovery
- Identify framework, application architecture (monolith, modular monolith, microservices), controller/router pattern, service/repository layers, DTOs, and exception-handling conventions.
- Check how authentication, authorization, and CORS are currently configured.

## 2. Backend Categories & Workflow Decisions
Evaluate only the areas relevant to the task:
- **API & Contracts:** REST, GraphQL, gRPC, WebSockets; versioning, request/response DTOs, validation.
- **Auth & Authorization:** JWT, OAuth2, sessions, SSO; RBAC, ABAC, resource-level permissions. Never rely on client-supplied `userId` or frontend guards for security.
- **CORS:** Treat CORS as browser-facing API/security configuration — never as a substitute for authentication or authorization.
- **Communication & Processing:** Synchronous vs. asynchronous/event-driven; queues, workers, schedulers.
- **Reliability & Transactions:** Atomicity, isolation, timeouts, retries, and idempotency (e.g. if an employee-creation API triggers an email notification, decide sync vs. async delivery, provider failure handling, and duplicate-prevention on retry).
- **Observability, Caching & Files:** Structured logs/metrics/traces; in-memory/distributed/HTTP caching; safe file uploads/storage.
- **Error Handling:** Return structured error responses; avoid leaking raw internal stack traces or database exceptions.

## 3. Backend Verification
- Run backend compile/test commands (e.g., `mvnw test-compile` / `pytest` / `npm test`).
- Separate **compilation/unit tests** from **live HTTP endpoint & RBAC verification**.
