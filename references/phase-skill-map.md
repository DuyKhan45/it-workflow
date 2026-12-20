# Phase skill map

IT Workflow keeps a four-phase gate. Practices below are adapted from senior engineering workflows, including [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills). The four-phase gate itself comes from the experimental Toeic workflow. Full source list: [sources.md](sources.md). They support a phase. They do not replace its gate.

| Phase | Core skill | Practices folded in |
|---|---|---|
| Router | `using-it-workflow` | Discover the phase, surface assumptions, stop on confusion, keep scope tight |
| BA | `ba-requirements-analysis` | Interview blocking questions, feature list, spec before code, human approval |
| Code | `code-incremental-implementation` | Technical plan, thin slices, coding standards, failing test first, repo-native commands, no silent scope growth |
| Test | `test-review-against-spec` | Trace each acceptance criterion to evidence, five-axis review, coding-standards check, unverified is not Pass |
| Ship | `ship-create-pr` | PR from the approved spec and Pass review; no production deploy in this phase |

Optional:

| When | Skill |
|---|---|
| Java/Spring stack installed and an API contract is in scope | `code-design-api-contract` |
| React/TypeScript stack installed and UI is in scope | `code-implement-ui` |
| NestJS stack installed and backend structure, HTTP, data, auth, tests, or runtime is in scope | `code-structure-feature-modules`, `code-implement-http-api`, `code-persist-relational-data`, `code-enforce-access`, `code-test-feature-modules`, `code-harden-runtime` |
| Next.js stack installed and App Router UI or data loading is in scope | `code-structure-app-features`, `code-fetch-and-mutate-data` |
| Playwright package installed and a browser flow needs evidence | `test-collect-browser-evidence` |
