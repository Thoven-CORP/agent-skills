# When the branch lands

Once per branch, before its PR into `main`:

- **Callers.** When the diff changes copy a user reads, `rg` the old sentence across `spec/` and `__tests__/` in both repos and run every file it hits. For a changed job, scope, model method or association, `rg -l '<ClassName>|<method>' spec` (with `spec/integration` and every `receive(:method)` stub), because the files you edited are not the files that call them (2026-11-05, 2026-11-18).
- **Full verify.** `bin/verify --base <integration branch>` on the mini; from the laptop that is `remote-verify` (`run-on-mini`). Paste its `THOVEN_VERIFY` block verbatim. Mutation runs on GitHub; locally only when Andres asks.
- **The user's view.** User-facing work is walked as a user by `qa-product` (law, "User-facing work is checked as a user").

- **Into the queue.** In the PR's tree: merge `origin/main`, run the repo's pre-enqueue (frontend `scripts/ci/pre-enqueue.sh`, backend `bin/pre-enqueue`), get the `review-change` pass, then `gh pr merge --auto`, which the Bash guard holds until both records exist for HEAD. Wait with `enforcement/bin/pr-queue-wait <owner/repo> <n>`. The order and its reasons: `enforcement/rules/branches-and-prs.md`, "Merge gate".

What CI runs: `TESTING.md`, "What CI runs".

**Done when:** the `THOVEN_VERIFY` block is pasted, user-facing work has its `qa-product` report, and `pr-queue-wait` exited 0.
