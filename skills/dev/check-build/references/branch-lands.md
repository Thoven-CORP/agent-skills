# When the branch lands

Once per branch, before its PR into `main`:

- **Callers.** Inspect the owners and consumers in the feedback plan. For a changed product promise, search both repositories for its old wording. For a job, scope, model method or association, follow its callers, including integration specs and stubs. Widen the check for uncovered behavior and report remaining gaps.
- **Full verify.** Run once for the combined integration branch landing in `main`, or when Andres asks. Compare the integrated commit to `origin/main` with `bin/verify --base origin/main` on the mini or `remote-verify --base origin/main` from the laptop. Paste the `THOVEN_VERIFY` block verbatim. The queue still runs the protected list. Mutation runs on GitHub and locally only when Andres asks.
- **The user's view.** User-facing work is walked as its users by `qa-product`.
- **Into the queue.** In the PR's tree, follow `enforcement/rules/branches-and-prs.md`, "Merge gate", then wait with `enforcement/bin/pr-queue-wait <owner/repo> <n>`.

What CI runs: `TESTING.md`, "What CI runs".

**Done when:** an integration branch's `THOVEN_VERIFY` block is pasted, user-facing work has its `qa-product` report, and `pr-queue-wait` exited 0.
