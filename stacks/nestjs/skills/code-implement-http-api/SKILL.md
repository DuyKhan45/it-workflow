---
name: code-implement-http-api
description: Adds or changes NestJS HTTP endpoints with validated input, correct status codes, and one error shape. Use when the Code phase changes controllers, request validation, or API responses in a NestJS app.
license: MIT
---

# Code — implement HTTP API

## Overview

Implement the HTTP edge of an approved feature. Controllers stay thin. Validation happens before business rules. Adapted from official NestJS agent skills, rewritten for this pack.

## When to Use

- The nestjs stack is installed
- The approved spec adds or changes an endpoint, request body, query, or error response

## Process

1. Confirm Code is allowed and `code-structure-feature-modules` layout is in place.
2. Keep one validation style in the app. Prefer Zod or another Standard Schema with `@Body({ schema })` on Nest 12+. If the app already uses class-validator, keep it.
3. Bind the validation pipe globally. Strip or reject unknown keys.
4. Convert path and query values; they arrive as strings.
5. Use Nest HTTP exceptions from the service. Keep one error body shape.
6. Set `@HttpCode()` when the default status is wrong: POST that creates nothing is 200, empty DELETE is 204.
7. Declare static routes before parametric routes on Express.
8. Verify with the repo test command and, when the app can run, `curl` a success, a bad body, and a missing resource.

## Rules

- Validate every body, query, and param that the spec constrains
- `@IsOptional()` lets `null` through; do not use it for "may be omitted, not null"
- `z.coerce.boolean()` treats `"false"` as true; use `z.stringbool()` for query booleans
- Do not return password hashes or internal columns
- A catch-all exception filter must rethrow or handle `HttpException`, or every 400 becomes 500
- CORS with credentials needs an explicit origin list

## Verification

- [ ] Invalid input returns 400 without reaching persistence
- [ ] Status codes match the spec
- [ ] Response bodies match the agreed shape
- [ ] Evidence is written in `TODO.md`
