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
  `claude --worktree <area>-thv-<n>` runs the same script.
- One ticket, one PR per repo, in any session: a Linear parent, a ticket worked directly, or a chain
  of same-area follow-ups that day gets one branch and one PR per repo, and every fix, follow-up and
  gap found in code it just changed is appended there. A new PR is for new work, never for the next
  fix. Each code PR into `main` pays a full merge-queue run whatever its size, so code PRs batch
  hardest; docs-only PRs cost attention, not CI minutes. Keep docs-only and code
  changes in separate PRs, since a code diff takes the docs-only PR off its fast path. (Andres,
  2026-11-08: one session opened 15 PRs, 4 of them needed.)
- **PR body.** Write every PR body with the `mattpocock-skills:pr` skill, using the law's "Lexicon"
  where it asks for `GLOSSARY.md`: a Summary picture (ASCII, or an uploaded image), Evidence before
  and after (the board-thread captures and the staging screenshot, uploaded so they render, never a
  local path), Merge Danger, and the ticket link line (workspace `WORKFLOW.md` §7: the id in the
  branch or title, or `Part of` / `Closes`). A parent ticket is named with no Linear magic word in
  front of its id (`Parent: THV-2233`), since `Part of`, `Refs` or `Related to` links the PR and moves
  the parent to In Review (2026-12-03: "Part of THV-2233" did it twice). Linear Diffs and Guided Reviews are on, and Andres
  reviews from the Linear ticket, where the guided review shows this body: evidence that is not in
  the body does not reach him (Andres, 2026-12-02; #848 and #650 carried none).
- Open a PR into `main` and push to it while the session still has known work for that ticket; arm
  auto-merge with `gh pr merge --auto` once its PR review passes. No PR waits for a go
  from Andres, UI included: he reviews screens on staging (Andres, 2026-11-05). The gate is the required checks green and the PR not DIRTY, never merge state CLEAN: read the required checks from the ruleset, `gh api repos/<owner>/<repo>/rules/branches/main` (branch protection returns 404 here). UNSTABLE from a pending check that is not required, such as the Cursor GitHub App's "Cursor Approval Agent: Pull Request Router", is not a hold. `main` runs GitHub's
  merge queue (THV-1707): a push to the PR runs no check, and `CI` passes in seconds only so the
  queue can take the PR (THV-1751). Before `gh pr merge --auto`, run the builder's check
  (`check-build`): the tests the diff reaches, and lint (Oxlint, the one frontend linter since THV-2213)
  and type-check as it runs them. The queue is the first CI run, and a failure there re-runs every PR
  behind it (#707 passed ESLint and failed oxlint in the queue). Then the PR enqueue check, one command
  in each repo, run from the PR's tree on its committed HEAD, in seconds: frontend
  `scripts/ci/pre-enqueue.sh` runs contract parity, every frontend copy of a backend contract and four
  small scans; backend `bin/pre-enqueue` runs `bin/ci fast`. Neither runs a test, and the frontend one
  runs no lint or type-check, so neither is the measurement of an exit criterion (THV-2412). Run it
  before arming; nothing holds the merge for it ("Merge gate"). The whole protected list
  (`config/merge-check-protected.txt`, about 240 backend spec files on every code PR) runs in the queue,
  never on the laptop. A backend change that adds a job or broadcast at a lifecycle point also runs
  the two delivery-oracle goldens it moves, by path (#556 passed its own seven spec files and failed
  `stream_names_oracle_spec` in the queue).
  The queue's own `CI` run, on the commit that will land, runs the change's tests plus
  `config/merge-check-protected.txt` and merges it with a merge commit; the nightly runs the
  whole suite. Green PR checks are not a merge: a
  queue failure takes the PR out of the queue unmerged, and `main` does not move. A PR into an
  integration branch has no queue and starts no `CI` run: a ticket PR there merges
  on its targeted test lines and its `review-change` pass (Andres, 2026-11-08). `CI` runs once, when the
  integration branch lands in `main`, through that PR's merge queue. A nightly or manual full run
  audits what selection skips.
  The method follows the PR's role:

  | PR | Merge |
  |---|---|
  | A ticket into `main` | `gh pr merge --auto`; the queue lands it as a merge commit |
  | A ticket into an integration branch | `gh pr merge --squash` on its targeted test lines and its `review-change` pass; no CI run |
  | Docs only into `main` (every path a doc, a skill or `.goosehints`) | `review-record --docs-only <sha>`, then `gh pr merge --auto`; no `review-change` |
  | A catch-up of `main` into an integration branch | `--merge`, so `main` stays an ancestor |
  | An integration branch landing in `main` | `gh pr merge --auto`; the queue's merge commit keeps each ticket's commit and THV id for later conflict resolution |

  Every merge line names source, target and method: "scheduling/improvements → main, merge commit".
  The queue has one method, and it is the merge commit, so an integration branch is never squashed.
  (#256 and #318 squashed 282 and 403 commits into one each, and later Private Lessons conflicts
  traced to a 470-file commit with no ticket id.)
- **Merge gate.** `thoven-guard-bash` holds a `gh pr merge` that names no `--squash`, `--merge` or
  `--rebase` and no `--disable-auto` until the PR's tree holds `review-<sha>` for the SHA it names with
  `--match-head-commit`, under `$(git rev-parse --git-common-dir)/thoven/`. `enforcement/bin/review-record`
  writes it after a `review-change` pass, or with `--docs-only` for a diff of only docs, skills and `.goosehints`
  (it reads the diff and refuses an empty one or any other path). Nothing else writes it; the guard refuses a command that names the
  path. No pre-enqueue record is required (Andres, 2026-12-04), and the frontend's `scripts/ci/pre-enqueue.sh`
  no longer writes one: it ran the reached tests on the laptop and refused or timed out on shared trees, and
  it now takes seconds and runs no tests (THV-2412). The order is:
  merge `origin/main` into the branch, run `review-change`, then `gh pr merge <n> --auto --match-head-commit
  $(git rev-parse HEAD)` and `pr-queue-wait`; a new commit needs a new record. The guard also refuses
  `--admin`, and a `-R`/`--repo` that is not the tree's `origin`. A refusal names the missing record
  and the command that writes it. (2026-12-02: #819 and the backend PR left the queue seven times in
  1.5 h with no pre-enqueue run and no review; only the review half still gates (2026-12-04, above); the gate's test is `enforcement/bin/thoven-guard-merge-gate-test`.)
- **Landing line.** The pull request that lands an integration branch in `main` lists every ticket
  the branch carries in its description, each with a closing word: `Closes THV-1, THV-2`. Take the
  list from the Project's tickets in Merged. Linear links a ticket by its id in the branch name, the
  pull request title or a closing word in the description, and the landing pull request's name
  carries no ticket ids, so it moves only the tickets the line names; without the line they stay
  Merged for ever. After the merge, read the Project's Merged tickets again: none is left.
- When an integration branch lands in `main`, retire it: remove its `worktree-projects.tsv` row and
  its tree, and point follow-up tickets at `origin/main`. A Project that continues cuts a fresh
  `<project-slug>/integration` from `main`.
- `~/thoven/agent-skills` takes no PRs: it is internal and runs no CI (Andres, 2026-11-09). Commit
  the exact paths in `git worktree add --detach <tmp> origin/main` and `git push origin HEAD:main`.
  Linear's GitHub integration is connected (Andres, 2026-12-02), so a commit that finishes a ticket
  writes `Fixes THV-<id>` in its message; after the push, read the ticket back as workspace
  `merged` does and move it with `set-status.js` when Linear missed it. Then reinstall the touched skills (README) and run `enforcement/sync.sh --apply` until `sync.sh`
  reports every harness copy matches. The law block in each product repo's `CLAUDE.md` does go
  through a PR: it rides the next PR already going into that repo, or one docs-only sync PR a day,
  and gets a PR of its own only when the change alters a command agents run. Commit and merge only
  on a branch in a tree, never in a `main` checkout: `co.thoven.sync` fast-forwards the clean `main`
  checkouts every 30 minutes.
- Unattended PR work: the auto-merge armed after the PR review lands it on green `CI`. The merge follows
  the method table above and the backend-first order below. The review is `dispatch-work/references/review.md` "Every PR".
  `pr-wait` runs `--until green`, since Thoven has no Greptile or Macroscope. For a PR into `main`,
  green means queued, not merged: then wait with `enforcement/bin/pr-queue-wait <owner/repo> <n>`,
  which exits 0 when the PR merges and 1 when it leaves the queue unmerged. On 1, read the failed
  `merge_group` run, fix it, push and arm auto-merge again. GitHub turns auto-merge off while a PR
  waits in the queue, so auto-merge off alone is not a rejection.
- Keep branches and PRs when moving hosts; remote checks use dedicated disposable mirrors, and
  coding uses separate worktrees.
- To hold a PR on purpose, apply the `do-not-merge` label, so the `do-not-merge` check fails until it
  is removed; writing Hold in the body is not a gate. Create a worktree the week you start, not
  before. Every Monday, `/modernize` asks whether the branch still earns its place, then brings it up
  to `main` (a merge commit on a shared integration branch). Each live worktree carries a gitignored
  `2.0_NEXT.md` with rebase state and roadmap position.

## Review and merge order

A builder's DONE is a claim. Once the whole change is built, main runs `review-change` on it once,
reads the review and the builder's proofs, and then merges.

## Skills for PR work

Watch a PR unattended: `/babysit-pr`, with `pr-wait --until green`. A PR into `main` that is only
behind needs nothing, since the queue tests it on the latest `main`; `/modernize` is for a DIRTY PR
or a shared integration branch (its verdict only). Inherited work or a dead session: `/takeover`.
The skill index: `orchestrate`, `references/skill-index.md`.

## What a PR runs, and before a feature merges into main

- **Contract gate:** nothing runs on `git push` (THV-1433). CI's `checks` job runs `pnpm run contract-check` on every PR; locally only `bin/verify --full` runs it. `pnpm run contract-manifest:check` is a manual, non-blocking heads-up that `~/thoven/backend` has drifted from the committed manifest; `.github/workflows/contract-manifest-sync.yml` checks the same drift weekly. What the required `CI` check runs on a PR, and the independent audits, are in `TESTING.md` → "What blocks a merge".
- **Gate the ship:** before a parent merges into `main`, an agent walks it with `qa-product` (law, "User-facing work is checked as a user") and CI runs on the integration PR. Skip only for single-line typo or copy fixes. Production proof lives in `/publish`.
- **Ship order:** when a change touches both repos, merge the backend PR first. Backend-first holds only for a backward-compatible change: the law's required-field rule. `promote.sh` orders production itself.
