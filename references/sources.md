# Sources

IT Workflow is a gated pack. The items below were used as sources. Adapted text is rewritten for this pack's four-phase flow.

## Workflow gate

- Source: experimental BA → Code → Test → Ship workflow in the Toeic Laravel/React project
- Repo: [https://github.com/DuyKhan45/toeic_hatran](https://github.com/DuyKhan45/toeic_hatran)
- Local reference used while designing this pack: `laravel-reactjs/.cursor/workflow`, skills, templates, and `workflow-gates`
- Used for: phase gates, human approval, artifact files, review verdict, PR after Pass

## Engineering practices

- Source: [https://github.com/addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)
- License: MIT, Copyright (c) 2025 Addy Osmani
- Used for: skill anatomy (`Overview`, `When to Use`, process, rationalizations, red flags, verification), interview blocking questions, spec before code, task breakdown, incremental slices, failing test first, five-axis review, git/PR hygiene
- Not copied as a 26-skill catalog. Practices were folded into this pack's phase skills.

## Coding standards

- Source: SOLID principles as named by Robert C. Martin in *Design Principles and Design Patterns* and later *Clean Architecture* writing
- Used for: single responsibility, open/closed, Liskov substitution, interface segregation, and dependency inversion in `rules/coding-standards.md`
- Not copied as a book summary. The pack states short, checkable coding rules for agents.

## NestJS stack

- Source: [https://github.com/nestjs/agent-skills](https://github.com/nestjs/agent-skills)
- License: MIT, Copyright (c) 2026-present Kamil Mysliwiec
- Used for: feature-module layout, HTTP validation, persistence safety, auth pitfalls, testing, and runtime hardening in `stacks/nestjs/`
- Not copied as the official `nestjs-*` skill names. This pack renames skills by the work they do and keeps them inside the Code gate.

## Next.js stack

- Source requested: [https://github.com/vercel-labs/next-skills](https://github.com/vercel-labs/next-skills)
- Current home: [https://github.com/vercel/next.js/tree/canary/skills](https://github.com/vercel/next.js/tree/canary/skills)
- Also used: [https://nextjs.org/docs/app/guides/ai-agents](https://nextjs.org/docs/app/guides/ai-agents)
- Used for: App Router file conventions, RSC boundaries, feature/common UI split, and data-loading choices in `stacks/nextjs/`
- Not copied as the official `next-*` skill catalog. Optimizer and cache-adoption workflows stay upstream. This pack keeps Code-phase structure and data skills.

## Formats

- Agent Skills `SKILL.md` format: [https://agentskills.io/specification](https://agentskills.io/specification)
- Agent Plugins `plugin.json` / `mcp.json`: [https://agent-plugins.org/specification](https://agent-plugins.org/specification)
- Cursor plugin manifest: [https://cursor.com/docs/reference/plugins](https://cursor.com/docs/reference/plugins)

## What this pack did not take

- Product code, homework specs, or environment files from the Toeic project
- The full Addy Osmani skill set, slash commands, or personas
