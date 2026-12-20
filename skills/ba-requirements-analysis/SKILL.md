---
name: ba-requirements-analysis
description: Writes business features and acceptance criteria before any product code. Use when the user asks for BA, requirements, a business spec, features, acceptance criteria, or when a feature or change has no approved BUSINESS.md yet.
---

# BA — requirements analysis

## Overview

BA produces the business contract for one job: who needs what, which features to build, and how success is checked. This phase writes `BUSINESS.md`. It does not write the implementation plan, choose architecture, or change product code.

## When to Use

- New work, unclear requirements, or no approved `BUSINESS.md`
- The user asks for BA, requirements, features, a spec, or acceptance criteria

Do not use this skill to plan implementation, implement, review, or open a PR.

## Process

1. Choose a kebab-case `<slug>`. Create `.workflow/work/<slug>/` if needed.
2. Read the repo enough to describe current behavior accurately. Read `.workflow/project.json`.
3. If the ask is missing who, why, success, or a binding constraint, interview. Ask one blocking question at a time and attach your best guess. Do not silently invent important business requirements.
4. Copy `templates/work/BUSINESS.md` to `.workflow/work/<slug>/BUSINESS.md`.
5. Fill every required section: objective, actors, features, current behavior, new behavior, testable acceptance criteria, out of scope, boundaries, assumptions, open questions.
6. List the features the coding agent must deliver. Each feature is a user-visible or operator-visible capability, not a file layout or framework choice.
7. Reframe vague asks into checkable success criteria. "Make it faster" needs a measurable target.
8. Leave `Status: draft`. Summarize the features, spec, and open questions.
9. **Stop.** Do not write `PLAN.md` or `TODO.md`. Do not implement, test, or open a PR in the same turn.

If one request bundles several independently testable capabilities, propose a short capability map first and wait for the human to accept the split. Then run BA per slug.

## Interview rules

- State a one-sentence hypothesis and a confidence number before the first question.
- Ask one question, then wait.
- Restate outcome, user, features, success, constraint, and out of scope.
- Treat "whatever you think" as not approved.

## Approval

When the user approves:

- Change only `Status: approved` and fill `Approved-by` / `Approved-at`
- If a blocking open question remains, do not approve; ask again
- After approval, stop and wait for a Code request

Never write `Status: approved` on your own.

## Output

- `.workflow/work/<slug>/BUSINESS.md`

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "This is small, skip the spec" | Small work still needs checkable acceptance criteria. |
| "I'll write the spec after the code" | That is documentation, not BA. |
| "The user was clear" | Features, current behavior, new behavior, and out of scope still need to be written down. |
| "I'll include the technical plan so Code is faster" | Planning belongs to the coding agent after approval. |
| "SOLID and folder structure are requirements" | Those are coding rules. BA records business features and constraints the business actually named. |

## Red Flags

- Editing product files during BA
- Writing `PLAN.md` or `TODO.md` during BA
- Choosing architecture, libraries, or module layout as if they were business features
- Acceptance criteria such as "make it better"
- Self-approving the spec
- Writing the spec and then coding in the same turn

## Verification

- [ ] `BUSINESS.md` contains every template section, including features
- [ ] Each feature maps to checkable acceptance criteria
- [ ] Status stays `draft` until the user approves
- [ ] This phase produced no `PLAN.md`, `TODO.md`, or product-code diff
