# NestJS feature structure

Adapted from nestjs/agent-skills `nestjs-feature` structure conventions (MIT). See pack `references/sources.md`.

## Layout

```text
apps/api/src/
  main.ts
  app.module.ts
  config/
  database/
  health/
  appointments/
    appointments.module.ts
    appointments.controller.ts
    appointments.service.ts
    appointments.repository.ts
    appointments.schemas.ts
    appointments.service.spec.ts
```

A monorepo may place the API under `apps/api`. Keep the same feature-folder rule inside that app.

## Where logic goes

- Controllers read params, call one service method, set status codes.
- Services own use cases. They do not take `Request` or `Response`.
- Repositories own queries. No raw SQL scattered through controllers.
- Shape checks belong in schemas or DTOs. Database checks belong in the service.
- Map to a response type. Never return ORM entities or rows.

## Modules

- One module per business capability.
- Feature folders hold everything for that feature.
- Read another feature through its exported service when its rules must run. Otherwise register only the query you need, without creating circular imports.
- Infrastructure modules: config, database, logging, mail.
- A cycle between feature modules means the boundary is wrong. Extract a third module. `forwardRef()` is last resort.
- No `@Global()` feature modules.
- No catch-all common module.

## Shared code

- Pure functions: `src/common/` or a feature-local helper file, with no Nest providers.
- Shared Nest providers: a named infrastructure module (`database`, `config`), not `SharedModule`.
- Do not copy the same helper into several features.

## Naming

- `appointments.module.ts` / `AppointmentsModule`
- `appointments.controller.ts` / `AppointmentsController`
- `appointments.service.ts` / `AppointmentsService`
- DTO classes end in `Dto`; schema files end in `.schemas.ts`
