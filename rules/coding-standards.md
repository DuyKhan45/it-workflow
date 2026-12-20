# Coding standards

Code follows the approved `BUSINESS.md` and these standing rules. A working shortcut that breaks the rules is not done.

## Scope

- Implement only the approved spec and the current `TODO.md` task.
- Do not add features, screens, endpoints, or refactors that the spec does not need.
- If the spec is missing or wrong, stop and return to BA. Do not invent product behavior in code.

## Plan before product code

- The coding agent writes `.workflow/work/<slug>/PLAN.md` and `TODO.md` from the approved spec.
- Each task has acceptance, a verify step, and likely files.
- Do not start product code until that plan exists for the current Code request.

## Readability

- Use names that match the business language in `BUSINESS.md`.
- Keep functions, components, and modules small enough to read without tracing unrelated files.
- Follow the repo's existing layout, formatter, and lint rules when they exist.
- Remove dead code, commented-out blocks, debug leftovers, and unused imports from the change.

## Structure and SOLID

- One module, class, or component has one reason to change.
- Keep HTTP handlers, UI components, and persistence from owning business rules.
- Depend on injected collaborators or clear interfaces, not hidden concrete construction inside domain logic.
- Extend behavior at a boundary instead of rewriting unrelated modules.
- Keep contracts honest: a replacement implementation must still satisfy the same inputs, outputs, and errors.

## Boundaries

- Validate input at the API or UI boundary.
- Keep secrets, credentials, and real personal data out of code, logs, fixtures, and screenshots.
- Ask first before new dependencies, public API changes, auth, migrations, or CI/CD, as `.workflow/project.json` requires.

## Verification

- When behavior changes and a test harness exists, write a failing test first, then the minimum code to pass.
- Run the repo commands from `.workflow/project.json`.
- Record evidence in `TODO.md`. Unverified work stays unverified.
- Do not weaken or skip a failing test to get a green result.

## Forbidden

- Coding from an idea with no approved spec
- Mixing unrelated cleanup into the current task
- Copy-paste blocks that duplicate a business rule in several places
- Silent catch-all error handling that hides failure
- Declaring Code done with no evidence
