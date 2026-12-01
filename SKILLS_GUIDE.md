# Skill Package & Loading Guide

This document defines how AI agents, contributors, and maintainers must discover and use skills in this repository.

It is the **repository-level contract**. Each skill's own `skills/<skill-name>/SKILL.md` remains that skill's authoritative runtime entry point.

## 1. Repository and Skill Structure

A skill may be a single-file skill or a modular package.

```text
repository/
├── README.md                 # Public overview and skill catalogue
├── AGENTS.md                 # Repository instructions for compatible agents
├── SKILLS_GUIDE.md           # This repository-wide loading and authoring contract
├── CONTRIBUTING.md
├── DEVELOPMENT_ROADMAP.md
└── skills/
    └── <skill-name>/
        ├── SKILL.md          # Mandatory master/orchestrator file
        ├── domains/          # Optional task-specific instruction modules
        ├── references/       # Optional detailed standards and reference material
        ├── templates/        # Optional reusable output templates
        ├── examples/         # Optional examples
        ├── scripts/          # Optional executable helpers
        └── tests/            # Optional validation scenarios and fixtures
```

Only create subfolders that contain useful files. A single-file skill is valid when its scope is small enough. A modular skill is appropriate when different task types need different detailed instructions.

## 2. Mandatory Agent Loading Protocol

When a skill is activated:

1. **Locate its skill directory.** Treat the directory containing its `SKILL.md` as the skill root.
2. **Read the complete master `SKILL.md` first.** It defines activation, scope, non-goals, safety, workflow, routing, and completion requirements.
3. **Resolve references relative to the skill root.** For example, `domains/ui.md` means `<skill-root>/domains/ui.md`, not a guessed workspace or global path.
4. **Follow the routing table and load every applicable referenced file.** A reference is an instruction to read the file when its stated condition applies, not merely a suggestion to notice its filename.
5. **Read nested references when the loaded module explicitly points to them.** Continue until all applicable instructions and dependencies are resolved.
6. **Use only relevant modules.** Do not load every domain, example, template, or reference by default. Load additional material when task discovery shows it applies.
7. **If a referenced file is missing or inaccessible,** report the exact relative path and continue only with the instructions that are actually available. Never pretend the missing instructions were read.
8. **Keep a compact context ledger** of loaded modules and relevant findings. Do not repeatedly read unchanged files without a reason.
9. **Before finishing,** check that all applicable mandatory modules were loaded and that the completion report identifies the modules used when relevant.

### Critical rule

**Do not treat `SKILL.md` as the entire skill when it references other files.** The master file is the orchestrator; the referenced files are part of the skill's instruction set. Read and apply all relevant files.

## 3. Responsibilities of Each File

| File | Responsibility |
|---|---|
| `SKILL.md` | Skill identity, trigger, boundaries, core workflow, routing table, mandatory gates, output contract |
| `domains/*.md` | Detailed instructions for a specific task domain or execution mode |
| `references/*.md` | Supporting technical standards, checklists, format details, constraints |
| `templates/*` | Reusable output structures; load when producing that artifact |
| `examples/*` | Illustrative examples; use as guidance, not as authority over explicit requirements |
| `scripts/*` | Deterministic helper tools; inspect dependencies and behavior before execution |
| `tests/*` | Validation scenarios, fixtures, expected behavior, and release checks |

The master file must not duplicate entire domain modules. It should summarize their purpose and specify exactly when to load them.

## 4. Requirements for Every Master SKILL.md

Every skill master file must include:

- Valid skill metadata (name and concise, trigger-focused description).
- Purpose, activation conditions, non-goals, and ecosystem boundaries.
- Core safety and operating principles.
- A routing table containing exact repository-relative paths and clear loading conditions.
- An explicit instruction to read each routed file before performing the matching work.
- Rules for resolving nested references relative to the skill root.
- Clarification and approval gates.
- Verification and quality requirements.
- Honest completion reporting, including limitations and unverified work.

Avoid vague routing such as "read relevant docs". Name the exact files and explain the trigger for each.

## 5. Routing and Dependency Rules

- Route by the actual task and discovered dependencies, not only by keywords.
- Load the smallest complete set of modules that covers the task.
- If one module refers to another, follow that dependency when applicable.
- Do not load unrelated modules simply because they exist.
- Do not silently skip a referenced mandatory module to save context.
- Do not assume a module exists in every skill. Check the actual directory.
- If instructions conflict, follow the skill's explicit precedence rules; if none exist, surface the conflict rather than silently choosing.

## 6. Installation and Portability

A modular skill must be distributed as its **complete skill directory**, preserving its internal relative paths.

For example, install:

```text
<agent-skills-directory>/
└── buildthis/
    ├── SKILL.md
    ├── domains/
    └── visualization/
```

Do not copy only `SKILL.md` when it references other files. That creates an incomplete installation.

The repository-level `SKILLS_GUIDE.md` is primarily for repository-wide discovery, contribution, and packaging. A skill installed independently must still explain its own runtime routing inside its own `SKILL.md`; it must not require this repository-level guide to be present in order to function.

## 7. README Catalogue and Repository Description

When adding, renaming, moving, or changing the release status of a skill:

1. Update the skill catalogue in `README.md`.
2. Update the repository layout example if the top-level structure changes.
3. Keep status labels evidence-based: Planned, Draft, Testing, or Stable.
4. Do not call a skill Stable until its documented validation scenarios pass.
5. Keep the GitHub repository description concise and consistent with the README. If repository metadata cannot be edited with the available tooling, explicitly report that limitation rather than claiming it was updated.

Suggested repository description:

> Modular AI agent skills for Claude Code and Google Antigravity, with task-specific instruction routing, reusable workflows, and evidence-based quality checks.

## 8. Change and Release Checklist

Before publishing a skill change, verify:

- [ ] The skill's `SKILL.md` exists and has valid metadata.
- [ ] Every path in its routing table exists with the exact spelling and case.
- [ ] Every referenced module has a clear purpose and loading condition.
- [ ] Nested references resolve relative to the skill root.
- [ ] No mandatory module is omitted from the routing table.
- [ ] The complete skill directory is included in the installation/package.
- [ ] README catalogue and repository layout are current.
- [ ] Validation scenarios cover normal, ambiguous, negative, and failure cases.
- [ ] Release status reflects executed evidence, not author confidence.

---

**Source of truth:** For repository-wide packaging and loading conventions, use this file. For a specific skill's behavior, use that skill's own `SKILL.md` and all applicable modules it references.
