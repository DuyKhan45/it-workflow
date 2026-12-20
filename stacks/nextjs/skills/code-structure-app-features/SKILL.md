---
name: code-structure-app-features
description: Structures a Next.js App Router UI by feature, with correct server and client boundaries and shared UI kept separate from routes. Use when the Code phase creates or extends a Next.js app, adds a page, or must keep common components from leaking into every route.
---

# Code — structure app features

## Overview

Organize Next.js by route and feature, keep Server Components as the default, and put shared UI in a clear common place. This skill supports `code-incremental-implementation`.

Adapted from the former `next-best-practices` skill in [vercel-labs/next-skills](https://github.com/vercel-labs/next-skills) and current Next.js agent guidance. That repository now points to [vercel/next.js skills](https://github.com/vercel/next.js/tree/canary/skills). Framework knowledge should also be read from the installed version's docs.

## When to Use

- The nextjs stack is installed
- Code creates the web app, a route, a layout, or shared UI

## Process

1. Confirm Code is allowed: approved `BUSINESS.md` and a user request to implement.
2. Read version-matched docs from `node_modules/next/dist/docs/` when that folder exists. Otherwise use the matching nextjs.org docs.
3. Follow App Router file conventions in [file-conventions.md](references/file-conventions.md).
4. Keep route files thin: load data, compose feature UI, handle route-level errors.
5. Put feature UI in a feature folder. Put truly shared presentational pieces in `components/` or `components/common/`.
6. Keep `'use client'` at the leaves that need state, effects, or browser APIs.
7. Follow [rsc-boundaries.md](references/rsc-boundaries.md).
8. Record the layout in `PLAN.md`.

## Layout

```text
apps/web/
  app/
    layout.tsx
    page.tsx
    (public)/
    (staff)/
  features/
    appointments/
    patients/
  components/
    common/
  lib/
```

Private folders prefixed with `_` are not routes. Route groups such as `(staff)` do not change the URL.

## Rules

- Default to Server Components
- Do not make a whole page a Client Component just because one widget is interactive
- Do not pass non-serializable values from server to client
- Shared buttons, form fields, and layout chrome go in `components/common/`, not copied into each feature
- Feature-specific UI stays in `features/<name>/`
- Do not fetch in `useEffect` when a Server Component can load the data
- Check the installed Next major version before using `middleware.ts` vs `proxy.ts`, and before treating `params` as sync or async

## Verification

- [ ] Routes use App Router conventions
- [ ] Client boundaries are limited to interactive leaves
- [ ] Shared UI is not duplicated across features
- [ ] Evidence is written in `TODO.md`
