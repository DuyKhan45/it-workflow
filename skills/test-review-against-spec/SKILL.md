---
name: test-review-against-spec
description: Reviews implemented code against the approved business document and records evidence. Use when the user asks to test, review, QA, or compare code with BUSINESS.md after Code claims the work is done.
---

# Test — review against spec

## Overview

Test compares the change with `BUSINESS.md`. This is an independent review, not a chance to add features.

## When to Use

- The user asks to test, review, or compare with the spec
- An approved spec exists and there is a diff or code to inspect

Do not use this skill to implement or to open a PR.

## Process

1. Read `BUSINESS.md`, `PLAN.md`, `TODO.md`, coding standards, `.workflow/project.json`, and the diff or changed files.
2. For each acceptance criterion, find evidence. Mark Pass, Fail, or Missing.
3. Record Extra work that is outside the spec.
4. Review this change on five axes: correctness, readability, architecture, security, and performance. Fail Required when the change breaks coding standards: mixed responsibilities, business rules in controllers or UI, duplicated rules, unreadable structure, or skipped verification.
5. Run the repo's test commands from `project.json` when they exist. If UI or a user flow changed, check it in the browser when the environment can run.
6. If `test-collect-browser-evidence` is installed and the spec has a browser flow, use it as one evidence source. Playwright is optional. Missing Playwright does not by itself fail a non-UI change.
7. Write `.workflow/work/<slug>/REVIEW.md` from the template.
8. Verdict:
   - **Fail** if any acceptance criterion is Fail or Missing, or any Critical/Required finding remains
   - **Pass** only when every acceptance criterion is Pass and no Critical/Required finding remains
9. Stop. Fail returns to Code. Pass waits for a Ship request.

Do not edit product code during Test unless the user asked you to review and fix.

## Severity

- **Critical**: wrong acceptance criterion, data loss, auth leak, broken main flow
- **Required**: must fix before Ship, including a coding-standards break that makes the change unsafe to extend or review
- **Optional**: does not block the PR

## Evidence rules

- Point to a file, command output, or observed behavior
- If a check could not run, put it under Unverified. Do not mark that criterion Pass on hope
- "The code looks fine" is not evidence
- Do not rely on the memory of the Code phase

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "The code looks fine" | Each acceptance criterion needs evidence. |
| "I just wrote it, so I know it works" | Test does not trust Code's memory. |
| "No test exists, skip the criterion" | Record Fail or Unverified. Do not Pass. |
| "I'll fix it and mark Pass" | Test does not self-approve after editing unless the user asked for both. |

## Red Flags

- Reviewing without opening `BUSINESS.md`
- Pass while an acceptance criterion has no evidence
- Pass while coding standards are broken
- Editing code and then marking Pass
- Treating out-of-scope wishes as requirements

## Verification

- [ ] `REVIEW.md` maps each acceptance criterion to evidence
- [ ] The verdict matches the findings
- [ ] Checks that could not run are listed under Unverified
- [ ] No PR was created
