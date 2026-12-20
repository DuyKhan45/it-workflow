# Next.js App Router file conventions

Adapted from vercel-labs/next-skills `next-best-practices` file conventions. Current official location: https://github.com/vercel/next.js/tree/canary/skills. Also read https://nextjs.org/docs/app/getting-started/project-structure.

## Special files

| File | Purpose |
|---|---|
| `page.tsx` | UI for a route |
| `layout.tsx` | Shared UI for a segment |
| `loading.tsx` | Loading UI |
| `error.tsx` | Error UI |
| `not-found.tsx` | 404 UI |
| `route.ts` | HTTP handler |

## Segments

- `[slug]` dynamic
- `[...slug]` catch-all
- `(group)` route group, omitted from the URL
- `_folder` private, not a route

## Version checks

- Next.js 14–15: `middleware.ts`
- Next.js 16+: `proxy.ts` may replace middleware; confirm with the installed docs
- Next.js 15+: `params` and `searchParams` may be promises; confirm with the installed docs
