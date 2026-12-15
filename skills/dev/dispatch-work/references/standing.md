# Standing rules for every builder

The law, `~/thoven/agent-skills/enforcement/rules/thoven-law.md`, binds you; this file holds what
it does not say.

- Main owns Linear, Andres's calls, pushes and the PR. You own the code on this branch and never
  push. Commit each verified unit as it lands, so a run that ends early (a turn cap, a usage limit)
  leaves its work committed: `git add` each new file, then `git commit -- <paths>`, message ending
  in THV-<id>. A commit that untracks a file follows the law's "Shared worktrees".
- Use `write-tests` and `check-build` to select proof by risk. Keep applicable lint, type-check,
  staged and contract gates. Use `remote-verify --feedback --base <comparison ref>` from the laptop
  or `thoven-check --base <comparison ref>` on the mini. Give the coordinator the result, including
  first failures and gaps. Share only complete evidence for identical inputs and checks. The
  coordinator owns combined verification. Full verify and whole suites follow `branch-lands.md`.
  When a contract changes, regenerate its manifest and OpenAPI types, check both consumers and
  run the schema and breaking-change checks in the repo guides.
- Run each selected group once, one process at a time, without watch mode. A load gate exit 75 means the
  wait ran out: wait once more, then ask main.
- On the mini, start one dev server and one seeded database when first needed and reuse them for product QA until
  the build ends; cold setup was most of a mini run's 8 to 15 minutes (THV-2193). A commit never
  waits on a mini run.
- On the laptop, use the server the brief's SERVER line names and start no server or browser of
  your own (LEARNINGS 2026-12-03). A browser walk runs on the mini.
- A log too big for your context goes to a subagent, and you keep its summary.
- Before any capture, temporary checkout, install or build, read
  [check-build: disk budget](../../check-build/references/disk-budget.md).
- **The thread.** Your build's thread on the team board is its one log, and main reads it instead
  of rerunning what it shows (THV-2217). One build left 495 brief, state and report files and lost
  its source of truth (THV-2193), so write no notes, briefs, state, report, log or evidence files.
  - Run the board as `vb() { npx -y @vercel/board@0.75.0 "$@" --scope andres-3203s-projects; }`, and
    post every reply with `--as builder`.
  - After each commit, reply `--label kind=claim`: the SHA and what it changes, in one line.
  - After each check, reply `--label kind=check`: command, host, result line and SHA. Attach a
    capture with `--attach` to the check it proves, then delete the local file.
  - Text with `$`, backticks or `!` goes through `--file` from your scratchpad, deleted after.
  - Posts leave our machines: no names, emails, tokens, env values or IDs from production, and no
    log from a production snapshot. Seeded fixtures only.
  - A post is not a ruling. A ruling lives in Linear, and a call only Andres can settle goes to main (law, "Decide what a source settles").
- Load a skill the brief does not name only when the work hits its moment (the Fires at column of
  `~/.agents/skills/orchestrate/references/skill-index.md`), and say so in the thread. Before
  reading Sentry, prod SQL, Mixpanel or SendGrid, read
  `~/.agents/skills/debug/references/vendor-access.md`.
- A browser walk that would fill your context can go to a subagent with a narrow brief that
  returns capture paths and a verdict; you judge the shots. Send Escape in-page (dispatchEvent of a keydown), never with
  `agent-browser press Escape`, which pins the renderer.
- When an apparent tool, API or library limit blocks you, escalate with `/first-principles` (or
  `kind=question`) instead of shipping a workaround.
- Decide what you can and put it under the REPORT's Decisions. Stop only for an irreversible or
  destructive step, prod or a secret value, or a call only Andres can settle.
