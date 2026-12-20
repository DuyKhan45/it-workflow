---
name: code-test-feature-modules
description: Writes focused NestJS unit and HTTP tests for the feature being changed. Use when the Code phase adds or fixes tests in a NestJS app.
license: MIT
---

# Code — test feature modules

## Overview

Cover the behavior changed by the current task. Prefer a service-rule test plus one HTTP test for the new route and its main error. Adapted from official NestJS testing skills.

## When to Use

- The nestjs stack is installed
- Code changed a NestJS rule, module, or endpoint

## Process

1. Follow the repo runner: Vitest in current `nest new` ESM apps, Jest in older CommonJS apps.
2. Unit-test a policy or mapper with plain construction when Nest is unnecessary.
3. Test a service with `Test.createTestingModule` and stubbed repositories.
4. Test a route with the real app module and Supertest, without leaving a listening port behind.
5. Apply the same global pipes and filters in tests as in `main.ts`, or register them as providers.
6. Use a separate database or schema per test file when tests run in parallel.
7. Assert the status code the contract names.

## Rules

- Do not sleep to test time; inject a clock
- Close the testing app in `afterAll`
- A feature module should boot in a test with its dependencies stubbed

## Verification

- [ ] The changed behavior has a focused test, or the skip reason is recorded
- [ ] Tests were run with the repo command
- [ ] Evidence is written in `TODO.md`
