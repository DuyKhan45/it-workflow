---
name: code-incremental-implementation
description: Plans and implements only an approved business spec in thin, verified slices that follow the coding standards. Use when the user asks to code, implement, plan implementation, or apply BUSINESS.md, and an approved spec already exists.
---

# Code — plan and incremental implementation

## Overview

The coding agent turns an approved business spec into a technical plan, then applies that plan one task at a time. Code does not rewrite the business contract, skip coding standards, or pass its own review for Ship.

## When to Use

- The user asks to code, implement, plan implementation, or apply the spec
- `.workflow/work/<slug>/BUSINESS.md` has `Status: approved`

If the spec is not approved, stop and return to BA.

## Process

1. Read `BUSINESS.md`, `.workflow/project.json`, `rules` or installed coding standards, existing `PLAN.md` / `TODO.md` if present, and `git status`.
2. If the spec and current code conflict, stop, name the conflict, and wait.
3. Write or refresh `.workflow/work/<slug>/PLAN.md` and `TODO.md` from the approved features. Break work into small tasks with acceptance, verify steps, and likely files. Order by dependency. Prefer vertical slices. Follow `rules/coding-standards.md`.
4. Work through `TODO.md` in order.
5. For each task: stay in scope, implement the smallest complete slice, verify with the repo's commands, write evidence into `TODO.md`, then continue.
6. When behavior changes, write a failing test first if the repo has a test harness. Then write the minimum code to pass. Then clean up with tests still green.
7. Discover commands from `.workflow/project.json` or the repo. Do not assume `npm test`.
8. If the spec is missing or wrong, stop and return to BA. Do not widen scope.
9. Do not do work listed as out of scope.
10. When every task is done, report and propose Test. Do not declare review Pass. Do not open a PR.

If `PLAN.md` or `TODO.md` already exist from an earlier workflow version, replace them with a coding-agent plan that matches the approved `BUSINESS.md` before writing product code.

## Implementation rules

- Follow the installed coding standards on every change
- Touch only files required by the current task
- Prefer a vertical slice that leaves the system working
- Keep the build and existing tests green between tasks
- Keep business rules out of controllers, UI components, and ad-hoc scripts
- Verify UI or user-flow changes in the browser when `project.json` asks for it and the environment can run
- If a stack skill is installed and the task matches it, follow that skill inside this phase
- If the Playwright package is installed and a task needs browser evidence, collect it; Playwright is optional and not required for Code to finish
- Do not commit unless the user asks
- Do not open a PR

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "The spec is incomplete, I'll add the rest" | Return to BA. |
| "I'll refactor nearby code while I'm here" | That is out of scope. Note it; do not do it. |
| "I'll test at the end" | A task is unfinished until it has verify evidence. |
| "I'll write the code, then add tests" | For behavior changes, the failing test is the proof the requirement was understood. |
| "It works, structure can wait" | Unreadable or tangled code fails the coding standards and Test. |
| "BA already wrote the plan" | The coding agent owns `PLAN.md` and `TODO.md`. |

## Red Flags

- Coding while `Status` is not `approved`
- Writing product code before `PLAN.md` and `TODO.md` exist for this Code request
- Implementing acceptance criteria that are not in the spec
- Breaking coding standards to finish faster
- Reporting done with no evidence
- Moving to Ship without Test
- Changing more than the current task needs

## Verification

- [ ] `PLAN.md` and `TODO.md` were written by Code from the approved spec
- [ ] Every `TODO.md` task is done and has evidence
- [ ] The diff stays inside the spec scope
- [ ] The change follows the coding standards
- [ ] Unverified items are listed
- [ ] No PR was created
