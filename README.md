# Claude & Antigravity Skills

A modular collection of reusable AI-agent skills for **Claude Code**, **Google Antigravity**, and compatible coding agents. Skills cover software implementation, cross-project migration, independent QA, and visual asset creation, with focused workflows and evidence-based quality checks.

> **One skill at a time. Real problems. Measurable quality. Less wasted context, not less engineering.**

## Why this exists

AI-assisted development can accelerate delivery, but poorly guided agents can:
- Guess when requirements are incomplete.
- Re-read unchanged files and repeat repository discovery.
- Consume excessive context on broad scans and verbose summaries.
- Accidentally change business rules during migrations or refactors.
- Copy components without understanding dependencies.
- Add duplicate packages or utilities.
- Claim success without meaningful verification.

This repository develops focused skills to reduce these failure modes. Token efficiency means eliminating duplicated work, not skipping necessary reasoning, tests, or safety checks.

## What is an agent skill?

A skill is a reusable package of instructions and optional references, templates, examples, or scripts that guides an agent through a specific category of work.

A skill may be a single `SKILL.md` or a modular directory. For modular skills, the master `SKILL.md` is the orchestrator and must route the agent to every applicable supporting file. **Install and load the complete skill directory, not just its master file.**

See [SKILLS_GUIDE.md](SKILLS_GUIDE.md) for the mandatory discovery, file-loading, packaging, and authoring contract.

## Principles

- **Correctness before speed.**
- **Context efficiency:** inspect relevant files once, record useful findings, and reuse them while they remain valid.
- **Clarify intelligently:** inspect project context before asking consequential questions.
- **Preserve intent:** do not silently change business rules.
- **Respect destination architecture:** reuse existing patterns and dependencies.
- **Minimal blast radius:** avoid unrelated edits and refactors.
- **Evidence over claims:** report what was actually tested and what remains uncertain.
- **Open and reusable:** publish skills with clear usage, compatibility notes, and a permissive license.

## Skill catalogue

| Skill | Purpose | Status |
|---|---|---|
| [BUILDTHIS](skills/buildthis/SKILL.md) | Adaptive software implementation and feature engineering across UI, backend, database, and architecture domains | Draft / validation |
| [COPYTHIS](skills/copythis/SKILL.md) | Cross-project component and feature migration with behavioral preservation and destination design isolation | Draft |
| [TESTTHIS](skills/testthis/SKILL.md) | Independent software QA and verification with executable evidence and structured reporting | Draft |

Only skills present in the repository's current default branch are listed here. Add a skill to this catalogue when its complete directory is published. Keep its status evidence-based.

Status lifecycle: **Planned → Draft → Testing → Stable**. A skill is not stable until it passes its documented scenarios in realistic projects.

## One-skill-at-a-time development

We aim to develop one focused skill per day, but quality gates take priority over the calendar.

For each skill:
1. Identify a recurring problem.
2. Define scope, triggers, non-goals, and success criteria.
3. Research relevant agent/platform capabilities.
4. Write concise core instructions and load-on-demand references.
5. Create clear, ambiguous, negative, and edge-case scenarios.
6. Test behavior and context/token efficiency.
7. Revise contradictions and weak instructions.
8. Publish compatibility notes and examples.
9. Mark stable only when acceptance criteria are met.

## Repository layout

```text
.
├── README.md
├── AGENTS.md
├── SKILLS_GUIDE.md
├── CONTRIBUTING.md
├── DEVELOPMENT_ROADMAP.md
├── LICENSE
└── skills/
    ├── buildthis/
    │   ├── SKILL.md
    │   ├── domains/
    │   └── visualization/
    ├── copythis/
    │   └── SKILL.md
    └── testthis/
        └── SKILL.md
```

Individual skills may contain additional `references/`, `templates/`, `examples/`, `scripts/`, or `tests/` directories. Their own master files define exact routing.

## Install a skill

### Claude Code

Copy the complete skill directory into the supported skills location, preserving its internal structure. For project-level installation, the common layout is:

```text
.claude/skills/<skill-name>/
```

### Google Antigravity

Copy the complete skill directory into the supported skills location, preserving its internal structure. For workspace-level installation, the common layout is:

```text
.agents/skills/<skill-name>/
```

Antigravity also supports user-level skills in its configured global skills location. Check current official documentation for the exact path and supported metadata for your installed version.

### General use

1. Copy the entire skill folder, including every referenced file.
2. Place it in the supported skill directory for your agent.
3. Start a task matching the skill's description.
4. The agent must read the master `SKILL.md`, then load all applicable routed modules and nested references.
5. Review the agent's plan, changes, tests, and limitations.

Platform support and discovery behavior can differ. We do not promise identical behavior across every agent or version.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SKILLS_GUIDE.md](SKILLS_GUIDE.md) before proposing a skill or change. Contributions should solve a real problem, avoid duplication, and include realistic validation scenarios.

## Roadmap

See [DEVELOPMENT_ROADMAP.md](DEVELOPMENT_ROADMAP.md) for current work and future candidates.

## License

Released under the [MIT License](LICENSE), allowing public use, modification, and redistribution subject to its terms.

## Disclaimer

Skills provide engineering guidance, not guarantees of correctness, security, regulatory compliance, or production readiness. Developers remain responsible for reviewing code, permissions, tests, and deployment decisions.
