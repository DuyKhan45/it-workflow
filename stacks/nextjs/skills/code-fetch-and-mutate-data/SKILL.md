---
name: code-fetch-and-mutate-data
description: Chooses Next.js data loading and mutation patterns for Server Components, Server Actions, and route handlers. Use when the Code phase reads or writes data from a Next.js app, including calls to a separate backend API.
---

# Code — fetch and mutate data

## Overview

Pick one data path per use case and avoid request waterfalls. Adapted from vercel-labs/next-skills data patterns and current Next.js docs.

## When to Use

- The nextjs stack is installed
- A page, form, or client widget must read or write data

## Process

1. Confirm Code is allowed and the approved spec names the data the UI needs.
2. If this repo has a separate backend API, the Next.js app calls that API. Do not open the database from the web app unless the spec says the web app owns persistence.
3. Read in Server Components when possible. Pass the result into Client Components.
4. Mutate with a Server Action or a backend API call from a form or client handler, matching the repo's existing pattern.
5. Use Route Handlers for webhooks or a public HTTP API owned by Next.js, not for ordinary page reads.
6. Fetch independent data in parallel with `Promise.all` or split Suspense boundaries.
7. Handle loading, empty, error, and success states the flow can reach.
8. Verify the user flow in the browser when `project.json` asks for it.

## Decision

| Need | Use |
|---|---|
| Page read, separate NestJS API | Server Component `fetch` to the API |
| Page read, Next-owned data | Server Component data function |
| Form mutation | Server Action or API call already used by the repo |
| Client read after interaction | Pass server data first; fetch on the client only if needed |
| Webhook or third-party callback | Route Handler |

## Rules

- Do not create a Next Route Handler that only proxies a NestJS GET the page could call on the server, unless the spec wants a browser-facing BFF
- Keep secrets and database URLs off the client
- Do not waterfall sequential awaits for independent reads
- Cache and revalidate according to the installed Next version's docs

## Verification

- [ ] Reads and writes use the pattern recorded in `PLAN.md`
- [ ] No secret is imported into a Client Component
- [ ] Loading and error states exist when the flow can reach them
- [ ] Evidence is written in `TODO.md`
