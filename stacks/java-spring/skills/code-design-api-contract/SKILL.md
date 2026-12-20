---
name: code-design-api-contract
description: Designs and implements stable Java or Spring API contracts. Use when the Code phase is active and the approved spec adds or changes REST endpoints, request or response types, validation, or module boundaries in a Java Spring project.
---

# Code — design API contract

## Overview

Define the contract before implementing it. This skill supports `code-incremental-implementation`. It does not start Code and does not skip approval.

## When to Use

- The java-spring stack is installed
- The approved spec changes an HTTP API, DTO, validation rule, or service boundary

Do not use this skill during BA, Test, or Ship except to read an existing contract.

## Process

1. Confirm Code is allowed: approved `BUSINESS.md` and a user request to implement.
2. Discover the repo's build tool. Prefer `./mvnw` or `./gradlew` over global tools. Follow the coding standards.
3. Write or update the request/response types and error shape first.
4. Validate at the HTTP boundary. Keep internal service code free of repeated request parsing.
5. Keep list endpoints paginated when the spec exposes a collection.
6. Prefer additive, optional fields over breaking changes. Ask first before changing a public API, as `project.json` requires.
7. Add or update tests with the repo's test command. Cover success, validation failure, and authorization when the spec includes them.
8. Record evidence in `TODO.md`.

## Contract rules

- One error body shape across endpoints
- 400/422 for invalid input, 401/403 for auth, 404 for missing resources, 409 for conflicts
- Do not leak internals in 500 responses
- Treat third-party responses as untrusted

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "I'll document the API after it works" | The types and tests are the contract. |
| "This internal endpoint does not need validation" | Internal callers still depend on the shape. |
| "I'll change the field type, clients can update" | Public API changes are ask-first. |

## Red Flags

- Implementing the controller before the request/response contract exists
- Different error shapes on different endpoints
- Breaking a public field without approval
- Running Code before `Status: approved`

## Verification

- [ ] Input and output types exist for each changed endpoint
- [ ] Error responses follow one format
- [ ] Boundary validation is in place
- [ ] Repo tests for the contract were run and recorded
