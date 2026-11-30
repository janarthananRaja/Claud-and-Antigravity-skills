# BUILDTHIS Domain: Database Engineering & Connectivity

Load this module when the task impacts schemas, entities, migrations, queries, or database connections.

## 1. Database Architecture & Schema Design
- **Database Type:** Support relational, document, key-value, graph, time-series, and embedded databases — never assume a single engine.
- **Schema Design:** Account for normalization, referential integrity, unique constraints, index strategy, soft deletion, audit fields, tenant isolation, and data lifecycle.

## 2. Migrations & Approval Gate
- Distinguish: **new schema**, **additive migration**, **destructive migration**, **rollback strategy**, and **backward-compatible deployment**.
- **Approval Gate (aligned with `SKILL.md`):** Present the migration plan and ask for explicit approval before executing destructive DDL (`DROP`, `TRUNCATE`, column removal) or modifying live/production data.

## 3. Connection Safety
- Never expose credentials in logs, reports, or generated diagrams.
- Report **connection configuration**, **credential availability**, and **live connectivity** separately.

## 4. Four Separate Verification States & Safe CRUD
Never conflate these four states:
1. **Schema Designed:** Entities, SQL, or migrations written.
2. **Connection Configured:** Driver, URL, or credentials placed in config.
3. **Live Connectivity Verified:** Application or CLI successfully connected to the running database.
4. **CRUD Verified:** Actual read/write/constraint operations executed and observed.

For **CRUD Verified**, use isolated test databases or approved test fixtures; ask before any live-data write, and verify cleanup when test data is created.
