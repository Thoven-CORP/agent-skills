# Repo facts

What a ticket's why, done and Check lines need to name about each repo. Read the section for the repo the ticket touches.

## Backend (Rails 7.2 API, PostgreSQL)

Pattern files come from the code, searched before a ticket names one:

| Looking for | Search |
|---|---|
| Controller | `app/controllers/api/v1/` |
| Service | `app/services/` (initialize, then call or create, then a result hash) |
| Serializer | `app/serializers/` |
| Job | `app/jobs/` (Solid Queue) |
| Model | `app/models/` |
| Spec and factory | `spec/`, `spec/factories/` |
| Migration | `db/migrate/` |

Rules a ticket names when they apply:

- Two auth systems: Users (Devise and JWT) and Students (a separate Devise model). Name which one the endpoint uses.
- Profile types are `Profile::ADMIN = 1, PARENT = 2, TEACHER = 3`. Use the helpers (`profile.teacher?`), never a string comparison.
- Soft deletes: filter with `where(archived_at: nil)` or `.active`.
- Every table uses `id: :uuid`.
- Production data has nils: safe navigation (`&.`) and a default.
- A service returns `{ success: true, data: ... }` or `{ success: false, error: "...", code: "..." }`.
- A serializer includes `JSONAPI::Serializer`. An error renders `{ error: "..." }` with a status.
- Specs use RSpec and FactoryBot, `type: :request` for the API, and the `sign_in(user)` helper.
- A migration runs in both environments: `rails db:migrate` and `RAILS_ENV=production rails db:migrate`.

Context files, read when the ticket reaches their domain:

| Domain | Read first |
|---|---|
| Any feature | `CLAUDE.md` |
| Database and models | `.claude/docs/ARCHITECTURE.md` |
| API endpoints | `.claude/docs/API_ROUTES.md` |
| Errors | `.claude/docs/COMMON_ERRORS.md` |
| Jobs and email | `.claude/docs/BACKGROUND_JOBS.md` |
| Deploy and migrations | `.claude/docs/DEPLOYMENT.md` |

What a backend Check can measure, by kind of work:

- Endpoint: a request spec on the response body, the status and the error shape.
- Query: no N+1 (`includes` or `joins` named), and the index the query needs.
- Authorization: the wrong role, the wrong owner and an archived user each refused.
- Concurrency: two simultaneous requests leave one result.
- Migration: reversible, and the add-before-remove order holds.

## Frontend (Next.js App Router)

Owner modules are the components and `lib/` modules that do the job today, found by search before a ticket names one. The ticket names the owner to extend, or what replaces it and where its callers go. The type templates in `frontend-templates/` hold the section shapes. A Check on a screen is an e2e test or a route with an expected state, and a computed-style read for a visual value.
