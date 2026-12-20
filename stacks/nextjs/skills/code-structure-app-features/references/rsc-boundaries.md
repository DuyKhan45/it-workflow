# Server and Client Component boundaries

Adapted from vercel-labs/next-skills `next-best-practices`.

## Rules

- Server Components can be async and can read server-only data.
- Client Components need `'use client'` and cannot be async.
- Pass serializable props across the boundary. No functions except Server Actions, no class instances, no ORM entities with methods.
- Keep `'use client'` as low as possible.
- A Server Component may import a Client Component. A Client Component may not import a Server Component module that uses server-only APIs.
- `useState`, `useEffect`, event handlers, and browser APIs belong in Client Components.

## Common mistakes

- Marking `layout.tsx` or `page.tsx` as client to use one hook
- Importing a server-only database client into a Client Component
- Hydration mismatches from `Date.now()`, `window`, or invalid HTML
