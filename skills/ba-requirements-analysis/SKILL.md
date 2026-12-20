---
name: ba-requirements-analysis
description: Writes business requirements and a task plan before any product code. Use when the user asks for BA, requirements, a business spec, acceptance criteria, or when a feature or change has no approved BUSINESS.md yet.
---

# BA — requirements analysis

## Overview

BA produces the business contract for one job. This phase writes documents. It does not change product code.

## When to Use

- New work, unclear requirements, or no approved `BUSINESS.md`
- The user asks for BA, requirements, a spec, or acceptance criteria

Do not use this skill to implement, review, or open a PR.

## Process

1. Choose a kebab-case `<slug>`. Create `.workflow/work/<slug>/` if needed.
2. Read the repo enough to describe current behavior accurately. Read `.workflow/project.json`.
3. If the ask is missing who, why, success, or a binding constraint, interview. Ask one blocking question at a time and attach your best guess. Do not silently invent important business requirements.
4. Copy `templates/work/BUSINESS.md` to `.workflow/work/<slug>/BUSINESS.md`.
5. Fill every required section: objective, actors, current behavior, new behavior, testable acceptance criteria, out of scope, boundaries, assumptions, open questions.
6. Reframe vague asks into checkable success criteria. "Make it faster" needs a measurable target.
7. Copy `templates/work/PLAN.md` and `templates/work/TODO.md`. Break the spec into small tasks with acceptance, verify steps, and likely files. Order by dependency. Prefer vertical slices.
8. Leave `Status: draft`. Summarize the spec and open questions.
9. **Stop.** Do not plan-implement, test, or open a PR in the same turn.

If one request bundles several independently testable capabilities, propose a short capability map first and wait for the human to accept the split. Then run BA per slug.

## Interview rules

- State a one-sentence hypothesis and a confidence number before the first question.
- Ask one question, then wait.
- Restate outcome, user, success, constraint, and out of scope.
- Treat "whatever you think" as not approved.

## Approval

When the user approves:

- Change only `Status: approved` and fill `Approved-by` / `Approved-at`
- If a blocking open question remains, do not approve; ask again
- After approval, stop and wait for a Code request

Never write `Status: approved` on your own.

## Output

- `.workflow/work/<slug>/BUSINESS.md`
- `.workflow/work/<slug>/PLAN.md`
- `.workflow/work/<slug>/TODO.md`

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "This is small, skip the spec" | Small work still needs checkable acceptance criteria. |
| "I'll write the spec after the code" | That is documentation, not BA. |
| "The user was clear" | Current behavior, new behavior, and out of scope still need to be written down. |
| "I'll start planning implementation in code" | PLAN.md is a document. Product files stay untouched. |

## Red Flags

- Editing product files during BA
- Acceptance criteria such as "make it better"
- Self-approving the spec
- Writing the spec and then coding in the same turn
- Tasks with no verify step

## Verification

- [ ] `BUSINESS.md` contains every template section
- [ ] Each acceptance criterion is checkable
- [ ] `PLAN.md` and `TODO.md` match the spec
- [ ] Status stays `draft` until the user approves
- [ ] This phase produced no product-code diff
