# IT Workflow

Gated coding workflow for any project: **BA → approve → Code → Test → Ship**.

Agents write requirements first, implement only an approved spec, review the change against that spec, then open a pull request. Job files live in `.workflow/work/<slug>/`.

## Install into a project

```bash
git clone <this-repo-url> it-workflow
./it-workflow/scripts/install.sh /path/to/project --stacks react-ts
```

Optional flags:

```bash
--stacks java-spring,react-ts
--packages playwright
```

Then edit `.workflow/project.json` with the project's commands, app URL, and PR base. If more than one stack is installed, keep the commands that match this repo.

Playwright is an optional package. Core Test does not depend on it.

## Phases

| Phase | Skill | Output |
|---|---|---|
| BA | `ba-requirements-analysis` | `BUSINESS.md`, `PLAN.md`, `TODO.md` with `Status: draft` |
| Code | `code-incremental-implementation` | Product change plus verify evidence in `TODO.md` |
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
rules/                  always-on workflow gates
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
```

## Practices

Phase skills fold in senior engineering practices: interview blocking questions, spec before code, small verified tasks, incremental slices, failing tests first, evidence-based review, and a PR that matches the spec. See [references/phase-skill-map.md](references/phase-skill-map.md).

The four-phase gate comes first. Supporting practices never replace approval, review, or Ship conditions.

## Develop this pack

```bash
python3 scripts/build-adapters.py
python3 scripts/validate.py
```

CI rebuilds adapters, validates the pack, and installs into a temporary project.

## License

MIT
