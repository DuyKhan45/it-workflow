---
name: using-it-workflow
description: Routes non-trivial coding work through BA, Code, Test, and Ship. Use when starting a task, when the user asks for requirements, implementation, review against a spec, or a pull request, or when deciding which workflow phase applies.
---

# Using IT Workflow

## Overview

Non-trivial work moves through four gated phases. Files on disk are the source of truth, not chat memory.

```text
BA → human approve → Code → Test → Ship
```

This router chooses the phase. It does not implement, review, or open a PR.

## When to Use

- A task arrives and the correct phase is unclear
- The user asks for BA, requirements, features, code, review, test, ship, or a PR
- A new session continues existing work

Do not use this skill to skip a gate or to start Code from an idea.

## Route

| User wants | Phase skill |
|---|---|
| Clarify requirements, BA, features, spec, acceptance criteria | `ba-requirements-analysis` |
| Plan implementation, implement, apply an approved spec, write code | `code-incremental-implementation` |
| Test, review, QA, compare code with the business spec | `test-review-against-spec` |
| Ship, create a PR, open a pull request | `ship-create-pr` |

If the phase is unclear, ask. Do not guess and jump to Code.

## Role split

- **BA** writes business features and acceptance criteria in `BUSINESS.md`. BA does not choose architecture or write `PLAN.md` / `TODO.md`.
- **Code** writes the technical plan, then implements it under `rules/coding-standards.md`.
- **Test** reviews against `BUSINESS.md` and the coding standards.
- **Ship** opens a PR only after Test Pass.

## Supporting practices by phase

Use these practices inside the active phase. They do not replace the phase skill or its gate.

| Phase | Practices to apply |
|---|---|
| BA | Interview one blocking question at a time. Surface assumptions. List features. Write a testable spec. Stop for approval. |
| Code | Write `PLAN.md` and `TODO.md` first. Implement thin vertical slices. Follow coding standards. Write a failing test first when behavior changes. Keep scope to the current task. Discover the repo's own commands from `.workflow/project.json`. |
| Test | Review against `BUSINESS.md` and coding standards. Check correctness, readability, architecture, security, and performance of this change. Record evidence per acceptance criterion. |
| Ship | Keep the PR scoped to the approved spec. Use the repo's PR base. Do not deploy production as part of Ship. |

Stack skills and optional packages load only when installed:

- `code-design-api-contract` for Java/Spring API work
- `code-implement-ui` for React/TypeScript UI work
- NestJS stack: `code-structure-feature-modules`, `code-implement-http-api`, `code-persist-relational-data`, `code-enforce-access`, `code-test-feature-modules`, `code-harden-runtime`
- Next.js stack: `code-structure-app-features`, `code-fetch-and-mutate-data`
- `test-collect-browser-evidence` when the Playwright package is installed and the change has a user-facing browser flow

## Artifacts

Each job has a kebab-case slug.

```text
.workflow/project.json
.workflow/work/<slug>/
  BUSINESS.md    BA
  PLAN.md        Code
  TODO.md        Code
  REVIEW.md      Test
  SHIP.md        Ship
```

Templates live in the pack under `templates/`. Project commands, PR base, and boundaries live in `.workflow/project.json`. Coding standards live in the pack rule installed with the project.

## Gates

1. Read existing artifacts and `git status` before acting.
2. Do not treat chat approval as enough. Code requires `BUSINESS.md` with `Status: approved`.
3. Do not change phase on your own. Finish the current phase, report, and stop.
4. On a new session, read the files. Do not restart work that artifacts still describe correctly.
5. Never overwrite another slug's artifacts. Do not delete a `TODO.md` that still has open tasks unless the user asks.
6. Code does not start product changes until it has written the current `PLAN.md` and `TODO.md`.

## Skip

Skip a full BA only when the user says the change is a typo or one-line fix, the request is already self-contained, and behavior does not change. Still write short acceptance criteria into `BUSINESS.md`. Set `Status: approved` only if the user also told you to proceed.

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "The user already explained it, I can code" | Explanation is not an approved spec. BA still records features, current/new behavior, and out of scope. |
| "I'll do BA and Code in one turn to save time" | The approval gate exists so the human can correct the spec before code exists. |
| "Chat said approved" | Only `Status: approved` in `BUSINESS.md` opens Code. |
| "This is a small repo, skip the workflow" | Non-trivial behavior changes still need a slug, gates, coding standards, and evidence. |
| "BA should also design the architecture" | Architecture and task planning belong to Code. |

## Red Flags

- Starting product code during BA
- BA writing `PLAN.md` or `TODO.md`
- Coding without `Status: approved`
- Coding without a current Code plan
- Ignoring coding standards
- Opening a PR while `REVIEW.md` is Fail or missing
- Running two phases in one turn
- Editing `.workflow/work/<other-slug>/`

## Verification

- [ ] Exactly one phase is running
- [ ] Artifacts use the correct slug under `.workflow/work/`
- [ ] No gate was skipped
- [ ] The turn stops after the current phase reports
