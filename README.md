# Claude & Antigravity Skills

A growing collection of modular, reusable AI-agent skills for **Claude Code**, **Google Antigravity**, and compatible coding agents. The repository brings together focused workflows for software engineering, feature migration, independent QA, UI/UX design, visual asset creation, technical explanations, and AI-to-AI collaboration.

> **Give agents clear responsibilities, load only the context a task needs, and verify work with evidence.**

## What this repository is for

AI coding agents are powerful, but broad prompts and repeated discovery can lead to duplicated work, unnecessary context usage, accidental behavior changes, weak verification, and confident claims without evidence.

These skills turn recurring engineering and creative workflows into reusable, task-focused instructions. They emphasize:

- **Clear responsibility boundaries:** implementation, migration, QA, design, explanation, visual production, and AI collaboration have distinct entry points.
- **Progressive instruction loading:** each skill has a master `SKILL.md` that routes the agent to the supporting modules needed for the current task.
- **Context efficiency:** inspect relevant files, keep useful findings, and avoid repeating unchanged discovery.
- **Change safety:** preserve existing behavior, project conventions, user changes, and sensitive data.
- **Evidence-based results:** distinguish what was implemented, statically checked, runtime-tested, and left unverified.
- **Portable packages:** install the complete skill directory so all routed modules remain available.

## Skill catalogue

| Skill | Use it for | Main focus |
|---|---|---|
| [AIBRIDGE](skills/aibridge/SKILL.md) | Coordinating Antigravity with external AI assistants such as ChatGPT, Gemini, or Claude | Browser-based AI-to-AI communication, review, collaboration loops, and controlled handoffs |
| [BUILDTHIS](skills/buildthis/SKILL.md) | Building new software, features, or extensions in an existing or greenfield project | Stack discovery, domain-based implementation, architecture, and verification |
| [COPYTHIS](skills/copythis/SKILL.md) | Moving a component, feature, workflow, or business capability between projects | Behavioral preservation, destination architecture, dependency mapping, and migration checks |
| [EXPLAINTHIS](skills/explainthis/SKILL.md) | Understanding concepts, code, data flows, workflows, or project architecture | Read-only explanations, adaptive depth, evidence provenance, and useful diagrams |
| [TESTTHIS](skills/testthis/SKILL.md) | Independently testing an application, feature, API, or cross-project implementation | Multi-layer QA, regression, security, accessibility, and reproducible evidence |
| [UI-DESIGN](skills/ui-design/SKILL.md) | Designing, prototyping, critiquing, and mapping product screens before implementation | Product understanding, visual direction, design engines, and handoff to BUILDTHIS |
| [VISUALTHIS](skills/visualthis/SKILL.md) | Creating, editing, converting, or animating visual assets | Images, logos, icons, SVGs, GIFs, and output validation |

Skill directories may include additional domains, engines, workflows, references, templates, examples, scripts, and tests. Use the master file as the entry point and follow its routing instructions. The catalogue lists skills present on the default branch; it does not imply that every skill has reached a stable release.

## How the skills work together

The skills are designed as a small toolkit with explicit handoffs rather than one oversized instruction set.

| Workflow need | Start with | Typical handoff |
|---|---|---|
| Understand an unfamiliar codebase or concept | EXPLAINTHIS | Read-only understanding; no automatic code changes |
| Design a new product experience | UI-DESIGN | Approved design blueprint → BUILDTHIS |
| Implement a feature or technical change | BUILDTHIS | COPYTHIS for cross-project migration; TESTTHIS for independent QA |
| Port existing functionality | COPYTHIS | TESTTHIS for independent parity and regression checks |
| Verify quality independently | TESTTHIS | Findings and evidence back to the developer |
| Produce non-UI visual assets | VISUALTHIS | Validated assets for the consuming project |
| Consult another AI or run an AI collaboration loop | AIBRIDGE | Reviewed guidance back to Antigravity for evaluation |

Use the narrowest skill that owns the requested work. A skill should not silently take over another skill's responsibility.

## Installation

Clone the repository:

```bash
git clone https://github.com/janarthananRaja/Claud-and-Antigravity-skills.git
cd Claud-and-Antigravity-skills
```

### Install with the provided scripts

The repository includes installer scripts for supported local environments:

- **Windows PowerShell:** `./install.ps1`
- **macOS / Linux:** `./install.sh`

Review the selected script before running it, especially when using a customized agent setup or installation path.

### Manual installation

Copy the **entire skill folder** into the skill directory supported by your agent. Keep all nested files and relative paths intact.

Common workspace-level layouts include:

**Claude Code**
```text
.claude/skills/<skill-name>/
```

**Google Antigravity**
```text
.agents/skills/<skill-name>/
```

Exact discovery paths and metadata support can vary by tool and version. Check the official documentation for your installed version rather than assuming every agent uses the same layout.

### Activate a skill

1. Start a task that clearly matches the skill's description.
2. Have the agent read that skill's complete `SKILL.md`.
3. Follow its routing table and load every applicable supporting module, including nested references where instructed.
4. Keep the full skill directory installed. Copying only `SKILL.md` can leave a modular skill incomplete.
5. Review the agent's changes, evidence, and stated limitations.

## Repository structure

```text
.
├── README.md
├── AGENTS.md
├── SKILLS_GUIDE.md
├── CONTRIBUTING.md
├── DEVELOPMENT_ROADMAP.md
├── LICENSE
├── install.ps1
├── install.sh
├── benchmarks/
├── shared/
│   └── knowledge-engine/
└── skills/
    ├── aibridge/
    ├── buildthis/
    ├── copythis/
    ├── explainthis/
    ├── testthis/
    ├── ui-design/
    └── visualthis/
```

Individual skill directories contain their own supporting modules. The shared knowledge engine provides an optional retrieval layer used by skills that explicitly support it; it does not override a skill's master instructions or safety gates.

## Repository guides

- [SKILLS_GUIDE.md](SKILLS_GUIDE.md) — mandatory discovery, routing, loading, packaging, and release conventions.
- [AGENTS.md](AGENTS.md) — repository-level instructions for compatible coding agents.
- [CONTRIBUTING.md](CONTRIBUTING.md) — requirements for proposing, changing, and validating skills.
- [DEVELOPMENT_ROADMAP.md](DEVELOPMENT_ROADMAP.md) — current development priorities and future skill candidates.

## Design principles

1. **Correctness before speed.** Efficiency must not weaken reasoning, testing, or safety.
2. **Inspect before assuming.** Discover the actual project stack, architecture, conventions, and dependencies.
3. **Load progressively.** Read the master skill first, then only the complete set of applicable modules.
4. **Preserve behavior and intent.** Do not silently change business rules or unrelated code.
5. **Respect approval boundaries.** Pause before destructive, production-impacting, security-sensitive, or paid actions when approval is required.
6. **Keep responsibilities separate.** Design, implementation, migration, explanation, visual creation, and independent QA are not interchangeable.
7. **Report evidence honestly.** Never claim a build, test, runtime interaction, or delivery check passed unless it actually ran and passed.
8. **Keep skills maintainable.** Prefer focused instructions and explicit routing over giant prompt files or duplicate guidance.

## Skill status and validation

A skill's presence in the catalogue means it is available in the repository, not that it is production-proven. Follow the status and validation notes inside the skill itself and in the development roadmap. Do not describe a skill as **Stable** until its documented scenarios have passed in realistic projects.

## Contributing

Contributions are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md) and [SKILLS_GUIDE.md](SKILLS_GUIDE.md). New skills should solve a recurring problem, define clear triggers and non-goals, route supporting instructions precisely, and include realistic validation scenarios.

## License

This repository is released under the [MIT License](LICENSE).

## Disclaimer

These skills provide workflow and engineering guidance. They do not guarantee correctness, security, regulatory compliance, or production readiness. Always review generated changes, permissions, test results, and deployment decisions.
