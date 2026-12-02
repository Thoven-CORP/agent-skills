# Standing rules for every builder

The law, `~/thoven/agent-skills/enforcement/rules/thoven-law.md`, binds you; this file holds what
it does not say.

- Main owns Linear, product calls, pushes and the PR. You own the code on this branch: commit as
  you go, by exact path, message ending in THV-<id>, and never push.
- A correction is an edit to the ticket: re-read THV-<id> in Linear and build to it as it stands.
  An exit criterion you think is wrong goes to main as a question.
- Checks: lint and type-check on the files you touched (`check-build`), plus the measurement each
  exit criterion names, once per commit. Before DONE, a backend change regenerates the contract
  manifest and the frontend OpenAPI types and runs `bin/ci fast --only guards,contract,schema`,
  plus `script/check_openapi_breaking` when the schema changes. A frontend change runs
  `api-types:check` and `contract-check`, and `pnpm run knip` when exports or files change. Heavy
  runs go to the mini (`run-on-mini`). Wider suites run when the branch lands.
- Tests run one file per run, one process at a time, no watch mode. A load gate exit 75 means the
  wait ran out: wait once more, then ask main.
- Set up once per build: one dev server and one seeded database, started when first needed and
  reused until the build ends. Cold setup was most of a mini run's 8 to 15 minutes (THV-2193).
  Commit and keep building while a mini run works; a commit never waits on one.
- Read by section: `rg -n` finds the spot, then read that line range. Route big logs and wide
  reads through a subagent and keep its summary.
- Before any capture, temporary checkout, install or build, read
  [check-build: disk budget](../../check-build/references/disk-budget.md).
- You do not run `bin/verify` or a whole suite. Those run once, when the branch lands
  (`check-build`, "When the branch lands").
- Dev server: on your own port, started once and stopped when the build ends. Delete your `.next-*`
  folder when you stop, and leave uncommitted the tsconfig.json include `next dev` adds.
- **The thread.** Your build's thread on the team board is its one log, and main reads it instead
  of rerunning what it shows (THV-2217). One build left 495 brief, state and report files and lost
  its source of truth (THV-2193), so write no notes, briefs, state, report, log or evidence files.
  - Run the board as `vb() { npx -y @vercel/board@0.57.0 "$@" --scope andres-3203s-projects; }`, and
    post every reply with `--as builder`.
  - After each commit, reply `--label kind=claim`: the SHA and what it changes, in one line.
  - After each check, reply `--label kind=check`: command, host, result line and SHA.
  - A capture is taken only when an exit criterion names one. Attach it with `--attach` to the
    check it proves, then delete the local file.
  - Text with `$`, backticks or `!` goes through `--file` from your scratchpad, deleted after.
  - Posts leave our machines: no names, emails, tokens, env values or IDs from production, and no
    log from a production snapshot. Seeded fixtures only.
  - A post is not a ruling. A ruling lives in Linear, and a product call goes to main.
- Shape code by [architecture-judgment.md](architecture-judgment.md): modules, interfaces, and what to ask main when a seam does not fit.
- Whether a user-facing change is walked as its users, and which journeys, is `qa-product`
  ("Pick the run", [SKILL.md](../../qa-product/SKILL.md)).
- Skills: load each skill the brief names, at its step, with the Skill tool; when it refuses, read that
  skill's `SKILL.md` in full. Load another only when the work hits a moment the brief missed (the Fires at column of
  `~/.agents/skills/orchestrate/references/skill-index.md`), and
  say so in the thread. Before reading Sentry, prod SQL, Mixpanel or SendGrid, read
  `~/.agents/skills/debug/references/vendor-access.md` for the org, project and tool to use.
- Browser driving and screenshots go to a Sonnet subagent with a narrow brief that returns paths
  and a verdict; you judge the shots. Send Escape in-page (dispatchEvent of a keydown), never with
  `agent-browser press Escape`, which pins the renderer.
- Decide what you can and write the ruling into your report. Stop only for an irreversible or
  destructive step, prod or a secret value, a product call, or a ticket so wrong every path is a
  guess.
