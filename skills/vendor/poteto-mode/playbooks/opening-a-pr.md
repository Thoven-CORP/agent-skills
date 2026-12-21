### Opening a PR

Invoked at the end of every other playbook.

Work from a git worktree off trunk, and keep unrelated work out of it. Rebase into small, landable commits. Run `/deslop` and `/no-comments` only when the user asks.

Title: `type(scope): subject`, naming a real symbol when one carries the change. Write the body with `/file-pr`, as `~/thoven/agent-skills/enforcement/rules/branches-and-prs.md` "PR body" says.

Stack follow-ups by base branch. Open PRs ready, through the run's PR tool with `draft: false`. Without one, use `gh pr create` without `--draft`, or `origin pr create --status open` when Origin's CLI resolves the repository. Opening a PR does not start a babysit.
