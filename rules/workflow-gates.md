# Workflow gates

Before non-trivial work, read the `using-it-workflow` skill and stay in the correct phase.

1. **BA** writes `.workflow/work/<slug>/BUSINESS.md` with features and acceptance criteria, then stops for approval. BA does not write `PLAN.md` or `TODO.md`.
2. **Code** runs only when `BUSINESS.md` has `Status: approved` and the user asks to apply it. Code writes `PLAN.md` and `TODO.md`, then implements under the coding standards.
3. **Test** compares the code with `BUSINESS.md` and the coding standards, then writes `REVIEW.md`.
4. **Ship** creates a PR only when `REVIEW.md` verdict is Pass.

Forbidden:

- Coding before the user asks for the Code phase
- BA writing the implementation plan
- Coding without a current `PLAN.md` and `TODO.md`
- Ignoring coding standards
- Self-approving a spec
- Shipping while review is Fail or Critical/Required findings remain
- Jumping from an idea to code or a PR

Project adapter: `.workflow/project.json`
Coding standards: installed `coding-standards` rule
