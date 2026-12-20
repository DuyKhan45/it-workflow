# IT Workflow

This project uses the IT Workflow pack. Non-trivial work follows four gated phases:

```text
BA → human approve → Code → Test → Ship
```

## Source of truth

- Project adapter: `.workflow/project.json`
- Job artifacts: `.workflow/work/<slug>/`
- Router skill: `using-it-workflow`
- Coding standards: installed workflow coding rules

Chat memory is not enough. If `BUSINESS.md` does not contain `Status: approved`, Code must not start.

## Role split

- **BA** analyzes the business and writes features plus acceptance criteria in `BUSINESS.md`.
- **Code** writes `PLAN.md` and `TODO.md`, then implements under the coding standards.
- **Test** reviews the change against `BUSINESS.md` and the coding standards.
- **Ship** creates a PR only when review Passes.

## Phases

1. **BA** writes `BUSINESS.md` and stops for approval. BA does not write the technical plan.
2. **Code** runs only when the spec is approved and the user asks to implement. Code plans first, then codes.
3. **Test** compares the change with `BUSINESS.md` and writes `REVIEW.md`.
4. **Ship** creates a PR only when `REVIEW.md` verdict is Pass.

Do not skip a phase. Do not self-approve a spec. Do not write ad-hoc code that ignores the coding standards. Do not open a PR while review is Fail or still has Critical/Required findings.

## How to ask

- "Do BA for …" / "Write the business spec for …"
- "Approve spec `<slug>`", then "Code spec `<slug>`"
- "Test/review `<slug>` against the business spec"
- "Ship / create a PR for `<slug>`"

## Verify

- Prefer the commands in `.workflow/project.json`
- For UI or user-flow changes, check the local app URL when it can run
- If a check cannot run, record it as unverified. Do not invent evidence
