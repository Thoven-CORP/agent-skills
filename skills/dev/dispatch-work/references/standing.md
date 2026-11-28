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
- Results go in your REPORT as command, host and result line. Write no notes, briefs, state or
  log files. A capture is saved only when an exit criterion names one, as one file under
  `~/.thoven-artifacts/THV-<id>/evidence/`, overwritten on each run. One build left 495 files and
  lost its source of truth (THV-2193).
- A user-facing change is walked as its users with `qa-product`
  ([walk.md](../../qa-product/references/walk.md)) when its exit criteria ask for it.
- Skills: [skills.md](skills.md) names the moment each Thoven skill fires. Load each one there.
- Browser driving and screenshots go to a Sonnet subagent with a narrow brief that returns paths
  and a verdict; you judge the shots. Send Escape in-page (dispatchEvent of a keydown), never with
  `agent-browser press Escape`, which pins the renderer.
- Decide what you can and write the ruling into your report. Stop only for an irreversible or
  destructive step, prod or a secret value, a product call, or a ticket so wrong every path is a
  guess.
