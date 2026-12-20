---
name: code-harden-runtime
description: Adds NestJS runtime basics such as validated config, health checks, structured logs, and shutdown hooks. Use when the Code phase prepares a NestJS app to boot safely in Docker or production-like environments.
license: MIT
---

# Code — harden runtime

## Overview

Make the NestJS process configurable, observable enough to operate, and safe to stop. Add only what the approved spec needs. Adapted from official NestJS production skills.

## When to Use

- The nestjs stack is installed
- Code adds config, health, logging, rate limits, OpenAPI, or process shutdown

## Process

1. Read config through `@nestjs/config` with startup validation. Do not scatter `process.env` through services.
2. Keep secrets out of git. Use `.env.example` for names only.
3. Add `GET /health` for process liveness. Add a readiness check that touches the database only when the spec asks for dependency health.
4. Use a class `Logger`, not `console.log`. Do not log secrets or patient data.
5. Call `app.enableShutdownHooks()` when the process runs in Docker or behind a proxy.
6. Listen on the configured host and port. In a container, bind `0.0.0.0`.
7. Enable CORS with explicit origins when a browser calls the API.

## Rules

- Do not invent Observe or paid APM keys
- Rate limits, OpenAPI, and Helmet wait until the spec or a later hardening job asks for them
- Behind Nginx, trust proxy settings only when the spec's deployment needs client IPs

## Verification

- [ ] Missing required config fails at startup
- [ ] Health endpoint matches the spec
- [ ] Process stops cleanly after SIGTERM when that check can run
- [ ] Evidence is written in `TODO.md`
