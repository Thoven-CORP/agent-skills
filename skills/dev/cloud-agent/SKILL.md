---
name: cloud-agent
description: Runs Thoven frontend and backend work in a claude.ai cloud session, where there is no laptop or Mac mini. Use when the session runs in the thoven-fullstack-dev environment or ~/.config/thoven/host.json does not exist.
---

# Cloud agent

The Thoven law applies unchanged. This skill swaps the laptop and the mini for what the cloud container has, and lists what it must not touch. Repos sit at `/home/user/frontend-remote` and `/home/user/backend-remote`; the rules clone sits at `~/thoven/agent-skills`.

## Pitfalls

- `ruby -v` must print the backend's `.ruby-version`. The image's Ruby in `/usr/local/bin` shadows rbenv, and a backend boot under it fails on `it` with a NameError. Fix: `rbenv global $(cat .ruby-version)` and link `ruby gem bundle bundler` in `/usr/local/bin` to `/opt/rbenv/shims`. (2026-12-14)
- After `apt-get install` in a live session, run `service postgresql restart`. The running server keeps its old binary and `db:prepare` fails with `undefined symbol` in `plpgsql.so`. (2026-12-14)
- A second clone at the same time returns HTTP 429. Clone one repo at a time, and attach a repo with `add_repo` before you clone it.
- A backend commit body ends `Publication Status: Not Published` before the attribution trailer, and no hook runs it here, so write it yourself.

## Start

1. `thoven-dev-up` starts Postgres and Redis. Run it again after a resume.
2. Backend: `cd backend-remote && rails s -b 0.0.0.0 -p 3001`. Frontend: `cd frontend-remote && pnpm run dev --port 3000`. Stop the servers you started.
3. `backend-remote/.env` and `frontend-remote/.env.local` are generated and hold no third-party keys.

## What replaces the laptop

| The law or a skill says | In the cloud |
|---|---|
| Heavy work runs on the mini (`run-on-mini`) | There is no mini. Run the narrow check here: `thoven-check`, one rspec file, `pnpm run test:run <path>`, `pnpm run type-check`. A whole suite or `bin/verify` is reported as blocked, as `run-on-mini` says when the mini is unreachable. |
| `thoven-guard-bash` and the user hooks | Not installed. Stage exact paths, read `git diff --cached --name-only`, and never undo a whole tree. |
| `agent-browser` in `qa-product` | Not installed. Playwright is preinstalled: `require('playwright')`, `chromium.launch()`. |
| `gh` for PRs | GraphQL is refused. Push `claude/<topic>-<timestamp>`, then `gh api repos/<owner>/<repo>/pulls -f title=… -f head=… -f base=main -F draft=true`. |
| Platform actions run on the laptop | The cloud reads platforms through connectors and never changes them: [references/connections.md](references/connections.md). |
| Keys stay on the laptop | The cloud has none. A flow that needs Stripe, Twilio, Daily, SendGrid, Loops or Google sign-in does not run here; say so and stop. |

## Stop and ask Andres

A production deploy or rollback, a Neon write or migration, a cohort or email send, and anything touching money or COPPA. `publish` and `promote.sh` are never run from the cloud.

**Done when:** each check's command and result is in your report, and every check the cloud could not run is named as blocked with the reason.
