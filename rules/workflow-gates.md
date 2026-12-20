# Workflow gates

Before non-trivial work, read the `using-it-workflow` skill and stay in the correct phase.

1. **BA** writes `.workflow/work/<slug>/BUSINESS.md` and stops for approval.
2. **Code** runs only when `BUSINESS.md` has `Status: approved` and the user asks to apply it.
3. **Test** compares the code with `BUSINESS.md` and writes `REVIEW.md`.
4. **Ship** creates a PR only when `REVIEW.md` verdict is Pass.

Forbidden:

- Coding before the user asks for the Code phase
- Self-approving a spec
- Shipping while review is Fail or Critical/Required findings remain
- Jumping from an idea to code or a PR

Project adapter: `.workflow/project.json`
