---
name: check-build
description: The builder's proof that a change's outcome works for each journey it reaches, plus the gates (lint, type-check, thoven-check). Use while building, before saying work is done, and when landing a branch or arming `gh pr merge --auto`.
---

# Check build

Proof is a demonstration, per journey, that the outcome works for each role the change reaches. Lint, type-check and `thoven-check` are gates: they show nothing broke, not that the outcome works. A full suite proves no regressions and is never an exit criterion. The repo's `TESTING.md` owns the commands.

## 1. Prove each journey

Take the roles and journeys from your plan, not only the ones the exit criteria name, and give each the proof that fits the change:

| Change | Proof |
|---|---|
| UI | A walk or capture as that role with `agent-browser`, at the persona's viewport, named in the report |
| API or payload | A request against the local backend and its response body |
| Core mechanism (scheduling, money, privacy, sign-in, the FE↔BE contract) | A test at the seam (`write-tests`) |

Run each proof on the base and again on the head. A proof that never showed the old behaviour proves the mock, not the fix.

**Done when:** every journey's proof shows the outcome, with its base run beside it.

## 2. Run the gates

- Lint and type-check the touched files (the changed-file rows of `TESTING.md`). Whole-repo lint is CI's.
- Commit, then run `scripts/thoven-check` (in this skill's folder) from the repo root. It runs the tests the commit's diff reaches once (frontend `vitest related`, backend `bin/verify --print-draft-specs`) and saves the result under the SHA. It runs on the mini whenever the Bash guard routes it there (`run-on-mini`); the laptop runs no suite.
- A full suite or full verify runs only when an integration branch lands in `main` or Andres asks ([references/branch-lands.md](references/branch-lands.md), "Full verify").

**Done when:** `thoven-check` printed `THOVEN_CHECK pass` for HEAD, or each first failure is fixed at its cause or raised by name (law, "Check once"). For each file a `THOVEN_CHECK_UNRUN` line names, run a spec that covers it, or say in the report why none is owed.

## 3. Report

Per journey: the role, the proof and why it fits, its result, host and SHA. Then each gate's result line and every check you skipped. In a build, reply each as `--label kind=check` in its thread; in main's own session, paste them in the reply. Then stop.

## Pitfalls

- Save the `Randomized with seed` line and the failure message from a spec's first failing run, and rerun that seed to reproduce it. A failure that does not reproduce on the seed leaves the gate through the quarantine with an owner ticket (`TESTING.md`). Keep batch output whole, since a filter that drops the seed loses the repro. (2026-11-18)
- Prove a failure was already on `main` without touching the shared tree: `git show origin/main:<file> | bin/rubocop --stdin <file>` for lint, a detached worktree for specs, because overwriting a file to see the base can eat another session's edit. (2026-11-18)
- A fix justified by one browser's behaviour is proven in that browser, or the report names the browser it ran in. (LEARNINGS 2026-08-08)

## References

- Landing a branch, once, before its PR into `main`: [references/branch-lands.md](references/branch-lands.md).
- Before a temporary checkout, dependency install, build or capture: [references/disk-budget.md](references/disk-budget.md).
