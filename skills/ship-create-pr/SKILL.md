---
name: ship-create-pr
description: Creates a pull request after business review passes. Use when the user asks to ship, create a PR, or open a pull request, and REVIEW.md verdict is Pass.
---

# Ship — create PR

## Overview

Ship opens a pull request for a reviewed change. This phase does not deploy production and does not change scope.

## When to Use

- The user asks to ship or create a PR
- `BUSINESS.md` is approved
- `REVIEW.md` verdict is Pass, with no remaining Critical/Required findings

If review has not passed, stop and return to Test or Code.

## Process

1. Read `.workflow/project.json`, `BUSINESS.md`, `REVIEW.md`, `TODO.md`, `git status`, the diff, recent log, and remote tracking.
2. If uncommitted changes remain, ask whether to commit. Do not commit unless the user asks.
3. Use the PR base from `project.json` unless the user names a different base.
4. Write `.workflow/work/<slug>/SHIP.md` from the template.
5. Push the branch when needed, then create the PR. The body comes from `SHIP.md`: business summary, spec/review links, test plan, out of scope.
6. Return the PR URL. Do not merge unless the user asks.

If `gh` or a remote is missing, draft the title, body, and base, and say the PR was not created.

## PR body

```markdown
## Summary
- [from BUSINESS.md]

## Spec / Review
- `.workflow/work/<slug>/BUSINESS.md`
- `.workflow/work/<slug>/REVIEW.md`

## Test plan
- [ ] [acceptance criterion or command that was run]

## Out of scope
- [...]
```

## Git rules for this phase

- Do not commit secrets, `.env`, vendor directories, or dependency trees
- Do not force-push
- Do not push `main` or `master` unless the user asks
- Keep the PR limited to this slug's change

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "A verbal review is enough" | Ship needs `REVIEW.md` with verdict Pass. |
| "I'll open the PR and fix it later" | Ship happens after Test Pass. |
| "I'll merge it while I'm here" | Merge is a separate request. |
| "I'll deploy production as part of Ship" | Production launch is outside this phase. |

## Red Flags

- Creating a PR while review is Fail
- PR body that does not match the spec
- Changing the base away from `project.json` without the user asking
- Force push

## Verification

- [ ] Ship entry conditions are met
- [ ] `SHIP.md` is written
- [ ] The PR exists, or the blocker is stated clearly
- [ ] The user received the URL or the draft PR text
