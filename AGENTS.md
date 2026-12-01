# Repository Agent Instructions

This repository contains modular AI-agent skills. Before changing, packaging, or documenting a skill:

1. Read `SKILLS_GUIDE.md` for the repository-wide skill discovery, loading, and packaging contract.
2. Read the target skill's complete `skills/<skill-name>/SKILL.md` before acting.
3. Treat that file as the skill's master/orchestrator, not necessarily its complete instruction set.
4. Follow its routing table. Resolve paths relative to that skill's directory and read every applicable referenced domain, reference, template, or other instruction file before performing the matching task.
5. Follow nested references when applicable. Do not assume that a filename mentioned in prose has been read.
6. Load only the smallest complete set of relevant modules. Never skip a mandatory module merely to save context.
7. If a referenced file is missing, report its exact path and do not pretend its instructions were available.
8. When adding or moving files, update the skill's master routing table, the root `README.md` catalogue/layout, and any affected references.
9. Package and install the entire skill directory whenever the master file references sibling files. Do not distribute only `SKILL.md`.
10. Preserve scope boundaries between skills and report verification evidence and limitations honestly.

The repository guide governs package conventions. The selected skill's own master file and all applicable routed modules govern task-specific behavior.

Agent compatibility note: tools differ in which root instruction filenames they auto-load. This `AGENTS.md` is a repository-level entry point for agents that support it; it does not replace the skill's own `SKILL.md` or guarantee automatic discovery on every platform.
