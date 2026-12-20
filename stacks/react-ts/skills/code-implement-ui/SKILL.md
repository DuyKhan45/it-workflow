---
name: code-implement-ui
description: Implements React and TypeScript UI changes against an approved spec. Use when the Code phase is active and the work builds or modifies components, pages, forms, or client state in a React TypeScript project.
---

# Code — implement UI

## Overview

Build the UI slice required by the approved spec. This skill supports `code-incremental-implementation`. It does not start Code and does not replace Test.

## When to Use

- The react-ts stack is installed
- The approved spec changes a component, page, form, or client-side flow

Do not use this skill to add Playwright or to review the change.

## Process

1. Confirm Code is allowed: approved `BUSINESS.md` and a user request to implement.
2. Follow existing component, routing, and state patterns in the repo, and the coding standards.
3. Implement the smallest UI slice that satisfies the current task.
4. Cover loading, empty, error, and success states when the flow can reach them.
5. Keep interactive elements keyboard reachable. Use the project's design tokens rather than a generic palette.
6. Run the repo's test, typecheck, or lint commands from `project.json` or `package.json`.
7. If the spec changes a user flow, verify it in the browser at the app URL when the environment can run.
8. If the Playwright package is installed and Test later needs durable browser evidence, that package collects it. This stack does not require Playwright.
9. Record evidence in `TODO.md`.

## UI rules

- Prefer composition over configuration objects
- Separate data fetching from presentation when the file would otherwise mix both
- Do not introduce a new state library unless the spec asks and `project.json` ask-first was cleared
- Do not restyle unrelated screens

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "I'll add empty and error states later" | A user flow is incomplete without the states the spec can reach. |
| "I'll install a UI kit to go faster" | New dependencies are ask-first. |
| "Typecheck is enough for a UI change" | If the flow is user-facing, check it in the browser when possible. |

## Red Flags

- Coding UI before the spec is approved
- Touching unrelated pages
- Shipping a flow with no loading or error handling when those states exist
- Treating a screenshot-less "looks fine" as verify evidence

## Verification

- [ ] The changed UI matches the current task's acceptance criteria
- [ ] Repo test/typecheck/lint commands were run when available
- [ ] Browser verification happened for user-flow changes, or the skip reason is recorded
- [ ] Evidence is written in `TODO.md`
