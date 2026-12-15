# When the branch lands

Once per branch, before its PR into `main`:

- **Callers.** When the diff changes copy a user reads, `rg` the old sentence across `spec/` and `__tests__/` in both repos and run every file it hits. For a changed job, scope, model method or association, `rg -l '<ClassName>|<method>' spec` (with `spec/integration` and every `receive(:method)` stub), because the files you edited are not the files that call them (2026-11-05, 2026-11-18).
- **Full verify.** Only for an integration branch landing in `main`, or when Andres asks; a ticket branch's proof is its targeted checks, and the queue runs the protected list (`TESTING.md`: backend "Diff verification", frontend "Verification gates"). `bin/verify --base <integration branch>` on the mini; from the laptop that is `remote-verify` (`run-on-mini`). Paste its `THOVEN_VERIFY` block verbatim. Mutation runs on GitHub; locally only when Andres asks.
- **The user's view.** User-facing work is walked as a user by `qa-product` (law, "User-facing work is checked as a user").
- **Into the queue.** In the PR's tree, follow `enforcement/rules/branches-and-prs.md`, "Merge gate", then wait with `enforcement/bin/pr-queue-wait <owner/repo> <n>`.

What CI runs: `TESTING.md`, "What CI runs".

**Done when:** an integration branch's `THOVEN_VERIFY` block is pasted, user-facing work has its `qa-product` report, and `pr-queue-wait` exited 0.
