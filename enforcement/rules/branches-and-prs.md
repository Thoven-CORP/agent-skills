# Branches, worktrees, PRs and merges

Thoven law (`thoven-law.md`) points here. Read this before you create a tree, push, open, review,
merge or watch a PR. A dispatched pane commits only; its main session pushes and opens the PR.

## Branches and PRs

- The unit of work is the Linear Project's integration branch. Match the ticket's Project, Kind and
  files to one row:

| # | Ticket | Where it runs |
|---|---|---|
| 1 | Review, Audit, Research, Verify | No tree. Read the Project's integration tree, or `git show`. |
| 2 | Design or Plan, docs only | No tree. Write at the issue's `Writes to:` path. |
| 3 | Build or Fix, Project has an integration tree | Work in that tree on the integration branch. Every commit ends with the ticket id. |
| 4 | First Build ticket of a Project | Cut the Project's canonical tree and remote branch `<project-slug>/integration`. |
| 5 | Build or Fix, no Project (hotfix, scratch) | Own tree on `<area>/thv-<n>` cut from `origin/main` with `--no-track`. |

- Create a tree with `~/thoven/agent-skills/enforcement/bin/thoven-worktree create <fe|be> <area> <n>
  --project <slug> --kind <kind>`. The script refuses read-only kinds, reuses a Project's tree, and
  copies the env file and installs dependencies. Add `--new "<reason>"` for a fresh tree when your
  files overlap another live tree's dirty files, or the work is risky and long. From Claude,
  `claude --worktree <area>-thv-<n>` runs the same script. Create a tree the week you start, not before.
- One parent issue gets one branch and one PR per repo (law), and so does a chain of same-area
  follow-ups that day: a new PR is for new work, never for the next fix. Each code PR into `main`
  pays a full merge-queue run whatever its size, so code PRs batch hardest. Keep docs-only and code
  changes in separate PRs, since a code diff takes the docs-only PR off its fast path.
- **PR body.** Write every PR body with `/file-pr`, using the law's "Lexicon" for product nouns: a
  Summary picture (ASCII, or an uploaded image), Evidence before and after (the board-thread captures
  and the staging screenshot, uploaded so they render, never a local path), Merge Danger, and the
  ticket link line (workspace `WORKFLOW.md` §7: the id in the branch or title, or `Part of` /
  `Closes`). Name a parent ticket with no Linear magic word in front of its id (`Parent: THV-2233`),
  since `Part of`, `Refs` or `Related to` links the PR and moves the parent to In Review. Andres
  reviews from the Linear ticket's guided review, which shows only this body, so evidence outside it
  does not reach him.
- Open a PR into `main` while the session still has known work for that ticket, and push to it. No
  PR waits for a go from Andres, UI included: he reviews screens on staging. The arming gate is the
  required checks green and the PR not DIRTY, never merge state CLEAN. Read the required checks from
  the ruleset, `gh api repos/<owner>/<repo>/rules/branches/main` (branch protection returns 404
  here). UNSTABLE from a pending check that is not required, such as the Cursor GitHub App's "Cursor
  Approval Agent: Pull Request Router", is not a hold.
- `main` runs GitHub's merge queue, and the queue is the first real CI run: a failure there re-runs
  every PR behind it. Before arming, run `check-build`'s gates, then the repo's pre-enqueue check from
  the PR's tree on its committed HEAD (frontend `scripts/ci/pre-enqueue.sh`, backend `bin/pre-enqueue`).
  What a push, pre-enqueue and the queue each run is in each repo's `TESTING.md` ("PR pushes and the
  merge queue"); the protected list runs in the queue, never on the laptop. Green PR checks are not a
  merge: a queue failure takes the PR out unmerged, and `main` does not move. A PR into an
  integration branch has no queue and starts no `CI` run; `CI` runs once, when the integration
  branch lands in `main`. The method follows the PR's role:

  | PR | Merge |
  |---|---|
  | A ticket into `main` | `gh pr merge <n> --auto --match-head-commit $(git rev-parse HEAD)`; the queue lands it as a merge commit |
  | A ticket into an integration branch | `gh pr merge --squash` on its risk-based proof and its `review-change` pass, without a CI run |
  | Docs only into `main` (every path a doc, a skill or `.goosehints`) | `review-record --docs-only <sha>`, then `gh pr merge <n> --auto --match-head-commit $(git rev-parse HEAD)`; no `review-change` |
  | A catch-up of `main` into an integration branch | `--merge`, so `main` stays an ancestor |
  | An integration branch landing in `main` | `gh pr merge <n> --auto --match-head-commit $(git rev-parse HEAD)`; the queue's merge commit keeps each ticket's commit and THV id for later conflict resolution |

  Every merge line names source, target and method: "scheduling/improvements → main, merge commit".
  The queue has one method, the merge commit, so an integration branch is never squashed.
- **Merge gate.** `thoven-guard-bash` holds a `gh pr merge` that names no `--squash`, `--merge` or
  `--rebase` and no `--disable-auto` until the PR's tree holds `review-<sha>` for the SHA it names with
  `--match-head-commit`, under `$(git rev-parse --git-common-dir)/thoven/`. `enforcement/bin/review-record`
  writes it after a `review-change` pass, or with `--docs-only` for a diff of only docs, skills and
  `.goosehints` (it reads the diff and refuses an empty one or any other path). For code it first runs
  `new-comments`, which refuses a ruling, incident or history note in an added comment. Nothing else writes it;
  the guard refuses a command that names the path. The order is: merge `origin/main` into the branch,
  run `review-change`, then `gh pr merge <n> --auto --match-head-commit $(git rev-parse HEAD)` and
  `pr-queue-wait`; a new commit needs a new record. The guard also refuses `--admin`, and a
  `-R`/`--repo` that is not the tree's `origin`. A refusal names the missing record and the command
  that writes it. The gate's test is `enforcement/bin/thoven-guard-merge-gate-test`.
- **Landing line.** The pull request that lands an integration branch in `main` lists every ticket
  the branch carries in its description, each with a closing word: `Closes THV-1, THV-2`. Take the
  list from the Project's tickets in Merged. Linear links a ticket by its id in the branch name, the
  pull request title or a closing word in the description, and the landing pull request's name
  carries no ticket ids, so it moves only the tickets the line names; without the line they stay
  Merged for ever. After the merge, read the Project's Merged tickets again: none is left.
- When an integration branch lands in `main`, retire it: remove its `worktree-projects.tsv` row and
  its tree, and point follow-up tickets at `origin/main`. A Project that continues cuts a fresh
  `<project-slug>/integration` from `main`.
- `~/thoven/agent-skills` takes no PRs and runs no CI. Commit the exact paths in
  `git worktree add --detach <tmp> origin/main` and `git push origin HEAD:main`. A commit that
  finishes a ticket writes `Fixes THV-<id>` in its message; after the push, read the ticket back as
  workspace `merged` does and move it with `set-status.js` when Linear missed it. Then reinstall the
  touched skills (README) and run `enforcement/sync.sh --apply` until `sync.sh` reports every harness
  copy matches. The law block in each product repo's `CLAUDE.md` does go through a PR: it rides the
  next PR already going into that repo, or one docs-only sync PR a day, and gets a PR of its own only
  when the change alters a command agents run. Commit and merge only on a branch in a tree, never in
  a `main` checkout: `co.thoven.sync` fast-forwards the clean `main` checkouts every 30 minutes.
- Watch a PR with `/babysit-pr` (`pr-wait --until green`; Thoven has no Greptile or Macroscope). For a
  PR into `main`, green means queued, not merged: wait with `enforcement/bin/pr-queue-wait
  <owner/repo> <n>`, which exits 0 when the PR merges and 1 when it leaves the queue unmerged. On 1,
  read the failed `merge_group` run, fix it, push and arm auto-merge again. GitHub turns auto-merge off
  while a PR waits in the queue, so auto-merge off alone is not a rejection.
- A PR into `main` that is only behind needs nothing, since the queue tests it on the latest `main`.
  A DIRTY PR, a shared integration branch behind `main`, or inherited work: workspace `WORKFLOW.md`
  (`/modernize`, `/takeover`).
- To hold a PR on purpose, apply the `do-not-merge` label, so the `do-not-merge` check fails until it
  is removed; writing Hold in the body is not a gate.
- Moving to another host keeps the branch and its PR; a remote check runs in a disposable mirror.
- When a change touches both repos, merge the backend PR first. That holds only for a
  backward-compatible change (the law's required-field rule). `promote.sh` orders production itself.
