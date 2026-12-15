---
name: check-build
description: The builder's proof that a change's outcome works for each journey it reaches, plus the gates (lint, type-check, thoven-check). Use while building, before saying work is done, and when landing a branch or arming `gh pr merge --auto`.
---

# Check build

Demonstrate the outcome for each journey and role the change reaches. Lint, type-check and `thoven-check` guard against regressions. `TESTING.md` owns repo commands.

## 1. Prove each journey

Take the roles and journeys from your plan, not only the ones the exit criteria name, and give each the proof that fits the change:

| Change | Proof |
|---|---|
| UI | A walk or capture as that role with `agent-browser`, at the persona's viewport, named in the report |
| API or payload | A request against the local backend and its response body |
| Core mechanism (scheduling, money, privacy, sign-in, the FE↔BE contract) | A test at the seam (`write-tests`) |

For a defect, show the behavior on the base beside the corrected result on the head. Use existing coverage if it catches the fault. Follow `write-tests` for new decisions, changed critical contracts and repeated failures. A static guarantee or product QA can suffice for ordinary presentation changes.

**Done when:** each affected journey has proof, including the original failure for a fix.

## 2. Run the gates

- Lint and type-check the touched files (the changed-file rows of `TESTING.md`). Whole-repo lint is CI's.
- Commit the change. From the laptop run `remote-verify --feedback --base <comparison ref>`, including for an unpushed commit. On the mini use `scripts/thoven-check --base <comparison ref>` from this skill against the clean checkout. Standalone changes compare to the target branch. Project tickets compare to their integration branch. Combined verification compares the integration branch to `origin/main`.
- `node scripts/verify/diff.mjs --feedback-plan --base <ref>` or `bin/verify --feedback-plan --base <ref>` shows selection, reasons, broadening and gaps. Check the actual results for execution. Each new RSpec run prepares a private local test database.
- Add `--evidence-only` to the feedback command for lookup without installing dependencies or running tests. Share completed results only for a matching resolved base, snapshot, inputs and checks. The coordinator owns combined verification. Staged checks, review, integration, queue and nightly gates stay independent.
- A full suite or full verify runs only when an integration branch lands in `main` or Andres asks ([references/branch-lands.md](references/branch-lands.md), "Full verify").

**Done when** the matching check passes or you have named and escalated each first failure or missing guarantee. Widen coverage for every `unverified` risk. A partial selection cannot pass.

## 3. Report

Per journey: the role, the proof and why it fits, its result, host and SHA. Include commands, resolved base, inputs, selected and executed checks, reuse, first failures and skipped checks. In a build, reply each as `--label kind=check` in its thread; in main's own session, paste them in the reply. `THOVEN_CHECK_WAIT` identifies the lock when a check queues. Separate preparation, verification wait, execution and elapsed time. Count overlapping waits once and report runner time separately.

Compare first useful feedback and verification per change on matched inputs. Track time from completion to merge, confirmed false failures per 100 comparable first attempts, removals for unreliability, duplicate runs, spend at comparable volume and production escapes. Mark unobserved fields unknown.

## Pitfalls

- Save the `Randomized with seed` line and the failure message from a spec's first failing run, and rerun that seed to reproduce it. A failure that does not reproduce on the seed leaves the gate through the quarantine with an owner ticket (`TESTING.md`). Keep batch output whole, since a filter that drops the seed loses the repro. (2026-11-18)
- Prove a failure was already on `main` without touching the shared tree: `git show origin/main:<file> | bin/rubocop --stdin <file>` for lint, a detached worktree for specs, because overwriting a file to see the base can eat another session's edit. (2026-11-18)
- A fix justified by one browser's behaviour is proven in that browser, or the report names the browser it ran in. (LEARNINGS 2026-08-08)

## References

- Landing a branch, once, before its PR into `main`: [references/branch-lands.md](references/branch-lands.md).
- Before a temporary checkout, dependency install, build or capture: [references/disk-budget.md](references/disk-budget.md).
