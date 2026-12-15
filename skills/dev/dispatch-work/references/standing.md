# Standing rules for every builder

The law, `~/thoven/agent-skills/enforcement/rules/thoven-law.md`, binds you; this file holds what
it does not say.

- Main owns Linear, product calls, pushes and the PR. You own the code on this branch and never
  push. Commit each verified unit as it lands, so a run that ends early (a turn cap, a usage limit)
  leaves its work committed: `git add` each new file, then `git commit -- <paths>`, message ending
  in THV-<id>. A commit that untracks a file follows the law's "Shared worktrees".
- A correction is an edit to the ticket: re-read THV-<id> in Linear and build to it as it stands.
  An exit criterion you think is wrong goes to main as a question.
- Checks follow the law's "Check once": lint and type-check on the files you touched, the
  measurement each exit criterion names, and `check-build`'s `thoven-check` once per commit (its
  `THOVEN_CHECK pass` line is the branch's test proof). Before DONE, a backend change regenerates the contract
  manifest and the frontend OpenAPI types and runs `bin/ci fast --only guards,contract,schema`,
  plus `script/check_openapi_breaking` when the schema changes. A frontend change runs
  `api-types:check` and `contract-check`, and `pnpm run knip` when exports or files change. You run
  no `bin/verify`, `remote-verify` or whole suite, and the PR enqueue check is not a test run: a
  full verify runs only when an integration branch lands in `main` or Andres asks (check-build
  `references/branch-lands.md`, "Full verify"). Heavy runs go to the mini (`run-on-mini`).
- Tests run one file per run, one process at a time, no watch mode. A load gate exit 75 means the
  wait ran out: wait once more, then ask main.
- On the mini, set up once per build: one dev server and one seeded database, started when first
  needed and reused until the build ends. Cold setup was most of a mini run's 8 to 15 minutes
  (THV-2193). Commit and keep building while a mini run works; a commit never waits on one.
- Read by section: `rg -n` finds the spot, then read that line range; whole-file reads were about
  11% of builder spend (LEARNINGS 2026-11-08). A log or read too big for your context goes to a
  subagent, and you keep its summary.
- Before any capture, temporary checkout, install or build, read
  [check-build: disk budget](../../check-build/references/disk-budget.md).
- On the laptop, use the server the brief's SERVER line names and start no server or browser of
  your own: builder servers and browsers beside main's slowed Andres's laptop (LEARNINGS
  2026-12-03). A browser walk runs on the mini (`run-on-mini`).
- **The thread.** Your build's thread on the team board is its one log, and main reads it instead
  of rerunning what it shows (THV-2217). One build left 495 brief, state and report files and lost
  its source of truth (THV-2193), so write no notes, briefs, state, report, log or evidence files.
  - Run the board as `vb() { npx -y @vercel/board@0.75.0 "$@" --scope andres-3203s-projects; }`, and
    post every reply with `--as builder`.
  - After each commit, reply `--label kind=claim`: the SHA and what it changes, in one line.
  - After each check, reply `--label kind=check`: command, host, result line and SHA.
  - A capture is taken only when an exit criterion names one. Attach it with `--attach` to the
    check it proves, then delete the local file.
  - Text with `$`, backticks or `!` goes through `--file` from your scratchpad, deleted after.
  - Posts leave our machines: no names, emails, tokens, env values or IDs from production, and no
    log from a production snapshot. Seeded fixtures only.
  - A post is not a ruling. A ruling lives in Linear, and a product call goes to main.
- Whether a user-facing change is walked as its users, and which journeys, is `qa-product`
  ("Pick the run", [SKILL.md](../../qa-product/SKILL.md)).
- Skills: when the Skill tool refuses a skill the brief's WORKFLOW names, read that skill's
  `SKILL.md` in full. Load another only when the work hits a moment the brief missed (the Fires at column of
  `~/.agents/skills/orchestrate/references/skill-index.md`), and
  say so in the thread. Before reading Sentry, prod SQL, Mixpanel or SendGrid, read
  `~/.agents/skills/debug/references/vendor-access.md` for the org, project and tool to use.
- Browser driving and screenshots go to a Sonnet subagent with a narrow brief that returns paths
  and a verdict; you judge the shots. Send Escape in-page (dispatchEvent of a keydown), never with
  `agent-browser press Escape`, which pins the renderer.
- When blocked by an apparent tool, API or library limit, escalate with `/first-principles` (or
  `kind=question`) instead of shipping a workaround; verify every number or claim a fast subagent
  returns before reporting it.
- Decide what you can and write the ruling into your report. Stop only for an irreversible or
  destructive step, prod or a secret value, a product call, or a ticket so wrong every path is a
  guess.
