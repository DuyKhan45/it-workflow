---
name: code-structure-feature-modules
description: Structures a NestJS backend as feature modules with clear controller, service, and persistence boundaries. Use when the Code phase creates or extends a NestJS app, adds a feature folder, or must keep shared code from becoming a catch-all module.
license: MIT
---

# Code — structure feature modules

## Overview

Organize NestJS by business feature, not by technical layer. This skill supports `code-incremental-implementation`. It does not start Code or skip an approved spec.

Adapted from the official NestJS agent skills in [nestjs/agent-skills](https://github.com/nestjs/agent-skills), rewritten for this pack's gates and work-based skill names.

## When to Use

- The nestjs stack is installed
- Code is creating the API app or adding a feature module

Do not use this skill during BA.

## Process

1. Confirm Code is allowed: approved `BUSINESS.md` and a user request to implement.
2. Check the installed Nest version (`npm ls @nestjs/core`) and the current docs index at `https://docs.nestjs.com/llms.txt` before relying on memory.
3. Read [structure.md](references/structure.md) and follow it.
4. Put each feature in its own folder: module, controller, service, repository, DTOs or schemas, and tests.
5. Keep `AppModule` as composition only: feature modules and infrastructure modules.
6. Share a provider by exporting it from one module and importing that module. Do not register the same class in two modules.
7. Put true shared infrastructure in focused modules such as config or database. Do not create a catch-all `CommonModule` or `SharedModule`.
8. Keep pure helpers as plain files. Anything with dependencies belongs in a small module.
9. Record the chosen layout in `PLAN.md`.

## Rules

- Controllers do HTTP only. Services hold rules. Repositories hold queries.
- One module per feature (`appointments`, `patients`), never top-level `controllers/` or `services/` folders
- Export as little as possible
- Avoid `@Global()` for feature modules
- Constructor injection only; never `new` a provider
- Never `import type` a class that Nest must inject
- No barrel `index.ts` inside a feature
- Start with module, controller, service, repository. Do not add CQRS or extra layers unless the feature needs them

## Verification

- [ ] New code lives in a feature or infrastructure module, not a layer dump
- [ ] Controllers contain no business rules or queries
- [ ] Shared code is a focused module or a plain helper, not a catch-all
- [ ] Evidence is written in `TODO.md`
