# When the branch lands

Once per branch, before its PR into `main`:

- **Callers.** Inspect the owners and consumers in the feedback plan. For a changed product promise, search both repositories for its old wording. For a job, scope, model method or association, follow its callers, including integration specs and stubs. Widen the check for uncovered behavior and report remaining gaps.
- **The check.** On the exact commit that will merge, run the tests its diff reaches: `remote-verify --feedback --base origin/main` from the laptop or `thoven-check --base origin/main` on the mini, plus type-check and `contract-check` when a payload changed. Money, sign-in or children's data widens it by naming the extra specs, never by running the suite. `main` runs the whole suite four nights a week and the release reads that result.
- **Full verify.** Only when Andres asks, with `THOVEN_ANDRES_ASKED=1` in front. The guard and `mini-run` refuse it otherwise, also inside a script. Paste its `THOVEN_VERIFY` block verbatim.
- **The user's view.** User-facing work is walked as its users by `qa-product`.
- **Into the queue.** In the PR's tree, follow `enforcement/rules/branches-and-prs.md`, "Merge gate", then wait with `enforcement/bin/pr-queue-wait <owner/repo> <n>`.

What CI runs: `TESTING.md`, "What CI runs".

**Done when:** the check passed on the merging commit, user-facing work has its `qa-product` report, and `pr-queue-wait` exited 0.
