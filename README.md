# IT Workflow

Gated coding workflow for any project: **BA → approve → Code → Test → Ship**.

BA writes business features first. After approval, the coding agent writes the technical plan and implements it under the coding standards. Test reviews the change against the spec and those standards, then Ship opens a pull request. Job files live in `.workflow/work/<slug>/`.

## Install into a project

```bash
git clone https://github.com/DuyKhan45/it-workflow.git
./it-workflow/scripts/install.sh /path/to/project --stacks nestjs,nextjs
```

SSH clone:

```bash
git clone git@github.com:DuyKhan45/it-workflow.git
```

Optional flags:

```bash
--stacks java-spring,react-ts,nestjs,nextjs
--packages playwright
```

Then edit `.workflow/project.json` with the project's commands, app URL, and PR base. If more than one stack is installed, keep the commands that match this repo.

Playwright is an optional package. Core Test does not depend on it.

## Phases

| Phase | Skill | Output |
|---|---|---|
| BA | `ba-requirements-analysis` | `BUSINESS.md` with features and `Status: draft` |
| Code | `code-incremental-implementation` | `PLAN.md`, `TODO.md`, product change, verify evidence |
| Test | `test-review-against-spec` | `REVIEW.md` with Pass or Fail |
| Ship | `ship-create-pr` | Pull request after review Pass |

`using-it-workflow` routes work to the correct phase. Do not skip a gate.

## Ask the agent

- "Do BA for password reset"
- "Approve spec password-reset"
- "Code spec password-reset"
- "Test password-reset against the business spec"
- "Ship password-reset"

## Layout

```text
skills/                 core skills, source of truth
stacks/                 optional stack skills
packages/playwright/    optional browser-evidence package
templates/              AGENTS.md, project.json, work artifacts
rules/                  always-on workflow gates and coding standards
adapters/               generated tool files, do not edit
scripts/                install, build adapters, validate
```

After install, a project contains:

```text
AGENTS.md
.workflow/project.json
.workflow/work/<slug>/
.agents/skills/
.cursor/skills/
.cursor/rules/workflow-gates.mdc
.cursor/rules/coding-standards.mdc
.workflow/coding-standards.md
```

## Practices

Phase skills fold in senior engineering practices: interview blocking questions, spec before code, small verified tasks, incremental slices, failing tests first, evidence-based review, and a PR that matches the spec. See [references/phase-skill-map.md](references/phase-skill-map.md).

The four-phase gate comes first. Supporting practices never replace approval, review, or Ship conditions.

## Sources

This pack uses and adapts the following sources. Keep the source named when reusing an idea from them.

- Four-phase gate `BA → approve → Code → Test → Ship`, artifact files, and approval rules: experimental workflow on [DuyKhan45/toeic_hatran](https://github.com/DuyKhan45/toeic_hatran) (`laravel-reactjs`)
- Skill anatomy, phase practices, and engineering workflows: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)
- SOLID design principles named in the coding standards: Robert C. Martin, *Design Principles and Design Patterns*
- NestJS stack skills adapted from [nestjs/agent-skills](https://github.com/nestjs/agent-skills)
- Next.js stack skills adapted from [vercel-labs/next-skills](https://github.com/vercel-labs/next-skills) and the current [Next.js skills](https://github.com/vercel/next.js/tree/canary/skills)
- Skill format: [Agent Skills specification](https://agentskills.io/specification)
- Portable plugin manifest: [Agent Plugins specification](https://agent-plugins.org/specification)

Details: [references/sources.md](references/sources.md)

## Develop this pack

```bash
python3 scripts/build-adapters.py
python3 scripts/validate.py
```

CI rebuilds adapters, validates the pack, and installs into a temporary project.

This repository is the workflow pack only. Do not commit or push consumer project files, install leftovers, secrets, or `.workflow/` artifacts created while testing. Pack-only rules live in [rules/pack-repo.md](rules/pack-repo.md).

## License

MIT
