---
name: code-incremental-implementation
description: Implements only an approved business spec in thin, verified slices. Use when the user asks to code, implement, or apply BUSINESS.md, and an approved spec already exists.
---

# Code — incremental implementation

## Overview

Code applies the approved spec one task at a time. It does not rewrite the business contract and does not pass its own review for Ship.

## When to Use

- The user asks to code, implement, or apply the spec
- `.workflow/work/<slug>/BUSINESS.md` has `Status: approved`

If the spec is not approved, stop and return to BA.

## Process

1. Read `BUSINESS.md`, `PLAN.md`, `TODO.md`, `.workflow/project.json`, and `git status`.
2. If the spec and current code conflict, stop, name the conflict, and wait.
3. Work through `TODO.md` in order.
4. For each task: stay in scope, implement the smallest complete slice, verify with the repo's commands, write evidence into `TODO.md`, then continue.
5. When behavior changes, write a failing test first if the repo has a test harness. Then write the minimum code to pass. Then clean up with tests still green.
6. Discover commands from `.workflow/project.json` or the repo. Do not assume `npm test`.
7. If the spec is missing or wrong, stop and return to BA. Do not widen scope.
8. Do not do work listed as out of scope.
9. When every task is done, report and propose Test. Do not declare review Pass. Do not open a PR.

## Implementation rules

- Touch only files required by the current task
- Prefer a vertical slice that leaves the system working
- Keep the build and existing tests green between tasks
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

## Red Flags

- Coding while `Status` is not `approved`
- Implementing acceptance criteria that are not in the spec
- Reporting done with no evidence
- Moving to Ship without Test
- Changing more than the current task needs

## Verification

- [ ] Every `TODO.md` task is done and has evidence
- [ ] The diff stays inside the spec scope
- [ ] Unverified items are listed
- [ ] No PR was created
