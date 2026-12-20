---
name: code-enforce-access
description: Adds NestJS authentication or authorization with timing-safe credential checks and explicit route policies. Use when the Code phase changes sign-in, sessions, tokens, API keys, roles, or permission checks in a NestJS app.
license: MIT
---

# Code — enforce access

## Overview

Protect routes only when the approved spec asks for auth. Prefer Nest first-party auth packages over a hand-rolled JWT stack. Auth changes are ask-first in `project.json`.

Adapted from official NestJS auth skills.

## When to Use

- The nestjs stack is installed
- The approved spec adds or changes authentication or authorization

Do not add login, roles, or guards during an unrelated foundation job.

## Process

1. Confirm the spec includes access control and ask-first auth was cleared.
2. Check current Nest auth docs before using remembered Passport recipes.
3. Put every non-public route behind a global guard. Mark public routes explicitly.
4. Verify passwords with a hasher that still runs when the user is missing, so unknown emails are not faster.
5. Sign-in is POST with HTTP 200.
6. Load the current user and roles on each request. Do not trust stale token claims for authorization.
7. 401 means not authenticated. 403 means authenticated but not allowed.
8. Keep secrets in environment config. HS256 secrets need the length the library requires; never pad a short secret.

## Rules

- No custom crypto when a first-party hasher exists
- Route policy is not a substitute for record-level checks in the service
- Do not leak whether an email exists
- Tests may lower hasher cost; production cost stays high

## Verification

- [ ] Unauthenticated calls to protected routes return 401
- [ ] Authenticated but forbidden calls return 403
- [ ] Public routes are explicit
- [ ] Evidence is written in `TODO.md`
