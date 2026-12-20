# Definition of Done

Acceptance criteria answer "did we build the right thing?" Definition of Done answers "is this change finished to the standing bar?"

A task is done only when both are true.

## Standing bar

- Acceptance criteria for the task are met
- Behavior was verified at runtime or with the repo's tests, not only by reading code
- Existing tests still pass
- The change stays inside the approved spec
- No secrets, debug leftovers, or unrelated refactors
- Unverified checks are listed, not hidden
- `BUSINESS.md` remains the source of truth

## How phases use this

- **BA** writes acceptance criteria that can be checked
- **Code** does not mark a task done without evidence
- **Test** fails the review if the standing bar is unmet
- **Ship** does not open a PR until Test Passes
