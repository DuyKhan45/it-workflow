# AGENTS.md

This file guides agents working on the `it-workflow` pack itself.

The reusable assets are `skills/`, `stacks/`, `packages/`, `templates/`, and `rules/`. Do not copy this file into consumer projects. Consumer projects receive `templates/AGENTS.md` through `scripts/install.sh`.

## Pack rules

- `skills/` is the source of truth for core workflow skills.
- Keep Playwright in `packages/playwright`. Do not move it into core.
- Name skills by the work they do, not by a tool.
- Store consumer job artifacts under `.workflow/work/<slug>/` in the consumer project, never in this pack repo.
- Edit sources, then run `python3 scripts/build-adapters.py`. Do not hand-edit `adapters/`.
- Run `python3 scripts/validate.py` before considering a pack change done.
- Follow [rules/pack-repo.md](rules/pack-repo.md): do not commit or push accidental project files, secrets, or install leftovers.
- If a change uses an external source, record it in [references/sources.md](references/sources.md).

## Phase gates for pack development

This repository is the workflow pack, not a product app. Changes here still need a clear scope, validation, and no silent widening into unrelated tooling.
