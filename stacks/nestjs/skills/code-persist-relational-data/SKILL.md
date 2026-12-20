---
name: code-persist-relational-data
description: Adds or changes NestJS persistence with migrations, scoped queries, and safe concurrent writes. Use when the Code phase changes database access, schema, or transactions in a NestJS app.
license: MIT
---

# Code — persist relational data

## Overview

Keep queries in repositories, schema changes in migrations, and writes safe under concurrent requests. Adapted from official NestJS data skills. Ask first before migrations, as `project.json` requires.

## When to Use

- The nestjs stack is installed
- The approved spec adds or changes stored data

## Process

1. Keep the ORM already used by the repo. If none exists, pick one and record it in `PLAN.md`. Do not add a second ORM.
2. Register the database once at the root. Feature modules inject a repository or client; they do not open their own pools.
3. Use migrations. Do not use `synchronize: true` outside a throwaway local database.
4. Scope reads and writes in the query (`id` plus owner or tenant when the spec requires it).
5. Update with a targeted update, not load-then-`save()` of a whole entity.
6. Enforce uniqueness with a constraint and map the violation to 409. Do not rely on a pre-check alone.
7. Put check-then-write work in one statement or a short transaction. Do not call HTTP inside a transaction.
8. Store timestamps in UTC. Treat PostgreSQL `bigint` and `numeric` as values that may arrive as strings.

## Rules

- Controllers never query
- Health checks may use `SELECT 1`; business tables wait for the spec that needs them
- Secrets and connection URLs come from config, not source
- Pagination for growing lists uses a cursor or an explicit spec rule, not unbounded `findMany`

## Verification

- [ ] Schema change has a migration or an approved reason not to
- [ ] Queries live in a repository or equivalent data boundary
- [ ] Concurrent-unsafe update patterns are absent from the change
- [ ] Evidence is written in `TODO.md`
