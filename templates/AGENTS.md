# IT Workflow

This project uses the IT Workflow pack. Non-trivial work follows four gated phases:

```text
BA → human approve → Code → Test → Ship
```

## Source of truth

- Project adapter: `.workflow/project.json`
- Job artifacts: `.workflow/work/<slug>/`
- Router skill: `using-it-workflow`

Chat memory is not enough. If `BUSINESS.md` does not contain `Status: approved`, Code must not start.

## Phases

1. **BA** writes `BUSINESS.md`, `PLAN.md`, and `TODO.md`, then stops for approval.
2. **Code** runs only when the spec is approved and the user asks to implement.
3. **Test** compares the change with `BUSINESS.md` and writes `REVIEW.md`.
4. **Ship** creates a PR only when `REVIEW.md` verdict is Pass.

Do not skip a phase. Do not self-approve a spec. Do not open a PR while review is Fail or still has Critical/Required findings.

## How to ask

- "Do BA for …" / "Write the business spec for …"
- "Approve spec `<slug>`", then "Code spec `<slug>`"
- "Test/review `<slug>` against the business spec"
- "Ship / create a PR for `<slug>`"

## Verify

- Prefer the commands in `.workflow/project.json`
- For UI or user-flow changes, check the local app URL when it can run
- If a check cannot run, record it as unverified. Do not invent evidence
