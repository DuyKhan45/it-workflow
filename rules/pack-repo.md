# Pack repo rules

These rules apply only to the `it-workflow` repository. Do not copy them into consumer projects.

## Scope

This repo publishes the workflow pack. It is not a product app and not a place to store another project's code, specs, or secrets.

## Do not push project information

If install tests, sample apps, or consumer artifacts are created here by accident, keep them local. Do not commit or push:

- `.workflow/`
- `.agents/`, `.cursor/skills/`, copied consumer `AGENTS.md`
- `.env`, credentials, tokens, private keys
- `tmp-install/`, sample project trees, database dumps, logs
- dependency directories such as `node_modules/` or `vendor/`

If any of those files are already staged, unstage them before commit or push.

## Sources

When a skill, rule, or document uses an external idea, name the source in `references/sources.md` and in README. Do not present adapted material as unsourced original work.
