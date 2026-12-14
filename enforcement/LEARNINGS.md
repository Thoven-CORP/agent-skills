# Learnings — enforcement

Running log of what went wrong in real use and what changed. **Read before editing rules/thoven-law.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-04 — The pre-enqueue record is no longer required to arm auto-merge

**What happened.** The guard added on 2026-12-03 held every frontend `gh pr merge --auto` until `scripts/ci/pre-enqueue.sh` wrote its record. Andres reported that it is redundant with the commit hooks, slow, verbose, and heavy when several sessions share a machine, and that it made work unmergeable. On 2026-12-03 it refused to run on a shared tree with another session's uncommitted edits (exit 2), and `design-rules` tests timed out at 15 s under load.
**Why.** The check ran the whole suite again on a tree it could not isolate, so the shared folder, not the change, decided the result.
**What changed.** Andres said to turn the enforcement off on 2026-12-04. `hooks/thoven-guard-bash` no longer asks for `pre-enqueue-<sha>`; the review record is still required. `rules/branches-and-prs.md` ("Merge gate"), `skill-overrides/babysit-pr.SKILL.md` and `bin/thoven-guard-merge-gate-test` follow. The script and its record writer stay, as an optional command; the guard still refuses a hand-written record path. The testing infrastructure review that decides what replaces it is open.

---

## 2026-12-03 — The Bash guard holds `gh pr merge --auto` until pre-enqueue and review ran for HEAD

> reflect · 2026-12-03 · 34b5a095 · broken-rule · applied · seen 1

**What happened.** From 21:39 to 00:27, #819 and the backend PR left the merge queue seven times, about 1.5 h with production waiting. Neither pre-enqueue nor `review-change` ran before the queue, and the review that did run came after the prod tag.
**Why.** branches-and-prs.md asked for pre-enqueue and a review before arming auto-merge, but nothing checked it, and check-build, which holds the landing steps, never loaded.
**What changed.** Andres approved new check (a) on 2026-12-03. `hooks/thoven-guard-bash` holds every `gh pr merge` with no merge method and no `--disable-auto` until `$(git rev-parse --git-common-dir)/thoven/` holds `review-<sha>` and, in a repo with `scripts/ci/pre-enqueue.sh`, `pre-enqueue-<sha>`, for the SHA named by the required `--match-head-commit`; it refuses `--admin`, a `--repo` that is not `origin`, and any other command that names a record's path. `bin/review-record` is the review record's only writer, run by `review-change` step 5 on a pass; the frontend's pre-enqueue writes its record (frontend PR). branches-and-prs.md names the gate as "Merge gate". Tests: `bin/thoven-guard-merge-gate-test`, `bin/review-record-test`.

## 2026-12-03 — poteto-agent commits as it goes; mini-run stops a run by label

> reflect · 2026-12-03 · 34b5a095 · tooling · applied · seen 1

**What happened.** Nine poteto-agent builders hit `maxTurns: 60`, several with nothing committed. At 01:47 a `pkill -f` on the mini was refused and the agent read pids from `ps` by hand.
**Why.** `agents/poteto-agent.md` named no commit cadence and no stop before the cap. `bin/mini-run` had no way to end one run without a pattern kill.
**What changed.** poteto-agent.md: `git add` each new file, then `git commit -- <paths>` as each unit is verified. `mini-run --label <name>` records the run's pid and its start time on the mini and is refused while a live run holds the name; the record drops when the run exits. `mini-run --stop <name>` kills only that tree when the start time still matches, and otherwise removes the stale record and exits 3. `bin/mini-run-test` covers each case and checks that no process of a stopped run survives.

## 2026-12-03 — arena: causes cite a reproduction, mechanisms are traced, criteria are observed

> reflect · 2026-12-03 · 34b5a095 · correction · applied · seen 1

**What happened.** At 01:41 the arena brief for the Create account popup carried an unverified cause, "preload on mount of every page". The judge scored "reuses the in-flight fetch" from the code, and the candidate "ran no checks", so a warm-up that never runs on public pages shipped.
**Why.** `skill-overrides/arena.SKILL.md` let a brief state a cause without a reproduction, let the judge score a mechanism from code, and let Phase F verify without observing each criterion on the route.
**What changed.** The override gains a Pitfalls section: every known cause cites a reproduction (Phase A), the judge traces each claimed mechanism to where it mounts (Phase C), and Phase F observes each rubric criterion on the real route.

## 2026-12-02 — every PR body carries a picture and its evidence

> reflect · 2026-12-02 · 26f69803 · skill-gap · applied · seen 1

**What happened.** #848 and #650 merged with no evidence in their bodies. Andres reviews from the Linear ticket with Diffs and Guided Reviews on, so the body is what he sees.
**Why.** No skill wrote PR bodies.
**What changed.** `rules/branches-and-prs.md` gains "PR body": the `mattpocock-skills:pr` template (Summary picture, before and after Evidence uploaded so it renders, Merge Danger) plus the ticket link line, with the law's Lexicon for its GLOSSARY. dispatch-work §5 points at it. Also: Linear's GitHub integration is connected, so an agent-skills commit that finishes a ticket writes `Fixes THV-x` and is read back after the push.

---

## 2026-12-02 — babysit-pr reopens only a ticket with none of its own work merged

> reflect · 2026-12-02 · 4530f269 · correction · applied · seen 1

**What happened.** Session 4530f269 put a merged parent back to In Review three times after its PR merged.
**Why.** The override's "After the merge" step 2 reopened each closed ticket "whose work is not on its target branch", which a parent with one unmeasured criterion seemed to match.
**What changed.** `skill-overrides/babysit-pr.SKILL.md` step 2: reopen only a ticket none of whose own work merged, never the ticket whose PR just merged. WORKFLOW.md defines Done as the work in `main` (workspace LEARNINGS).

---

## 2026-11-30 — the law drops quoted rulings; poteto-mode proceeds only on a work ask

> reflect · 2026-11-30 · 1c87b338 · correction · applied · seen 23

**What happened.** A pendulum. The 11-12 instructions rewrite answered a 22,138-word decisions log with literal rules (rulings quoted, exactly as wide as his words, logged verbatim), and the 11-09 and 11-27 budget cuts removed the brakes ("nothing is drawn until he says yes", stay in the current mode) while keeping the accelerators. Across 23 sessions his raw dictation landed in specs, tickets and briefs (1c87b338, 26f69803), his analogies were built literally (01a20a6a), engineering detail went to him as questions (1c87b338, 96ab14f6), and brainstorms turned into work (0ed692bc, 6b300bb1).
**Why.** The law's Records put "Andres ruled" only on his quoted words, and "Own what you find" sent every edge case real users will hit to him. poteto-mode's "restate… then proceed", "Just do it" and "Never Block on the Human" carried brainstorms into work (6b300bb1: "Do not build do not build yet").
**What changed.** Law, Records: "Andres ruled" sits on a rule in plain product words with the date he said yes; his raw words stay in the session transcripts (Andres, 2026-11-30). Own what you find: a product call goes to Andres; an edge case is decided and stated in one line. New `skill-overrides/poteto-mode.SKILL.md`, a full copy of the patched installed skill with three lines changed: proceed only when the message asks for work, and a brainstorm or grill waits for the user's yes. An upstream poteto-mode update is now replaced by this copy until it is refreshed.

---

## 2026-11-12 — the landing line, and where a leftover problem goes

> session · 2026-11-12 · linear system · ruling · applied · seen 1

**What changed.** `rules/branches-and-prs.md` gains "Landing line": the PR that lands an integration branch in `main` lists every ticket with `Closes`. The law's "Scope" sends a leftover problem to a `Follow-up` or `Tech debt` ticket.
**Why.** Linear moves only the tickets a landing PR names.
Details: `releases/2026-11-12-linear-system.md`.

## 2026-11-12 — Builders start lean; Project documents have a size counter

> session · 2026-11-12 · meta-analysis · tooling · applied · seen 1

**What changed.** A dispatched pane launches with `config/builder-settings.json` (`--settings`), and `thoven-andres-mode` and `thoven-ticket-recall` stay silent when `THOVEN_PANE_ROLE=builder`. New `thoven-doc-size` hook denies a Linear save over its page's limit.
**Why.** Builders opened at about 101k tokens of main's toolbox, and the grill set hard page limits.
Details: `archive/releases/2026-11-12-instructions-rewrite.md`.

## 2026-11-12 — The law keeps what a builder acts on

> session · 2026-11-12 · meta-analysis · tooling · applied · seen 1

**What changed.** Branch, PR and merge rules moved to `rules/branches-and-prs.md` (four hard rules stay). "Where records live" and "Spec parity" became "Records and sources". "Design parity" is andres-mode's Nov 8 bullets, unchanged. "Targeted tests" points at `verify`; "Review order" left.
**Why.** Builders loaded PR law they never act on, and two meanings of the parity rule were both in force.
Details: `archive/releases/2026-11-12-instructions-rewrite.md`.

## 2026-11-09 — Frontend main froze for eight days behind one lint-baseline edit

> session · 2026-11-09 · 96e39a9f · tooling · applied · seen 1

**What happened.** `~/thoven/frontend` sat 359 commits behind GitHub from Nov 1 to Nov 9. thoven-sync logged "skipped, uncommitted changes" every 30 minutes and told nobody. Sessions started there read old code, skills and law; Andres had been fighting stale behaviour for days. The only tracked dirt was `oxlint-suppressions.json`, minus one entry for a file main had already deleted: the output of `oxlint --prune-suppressions` (frontend TESTING.md), most likely run by one of the 33 Codex sessions that worked in the main checkout on Nov 2. The backend also went dirty 311 times but recovered, because nothing there rewrites a tracked file and its main checkout was never moved off main.
**Why.** The sync refused on any tracked edit, though git only refuses when an incoming change touches the edited file; the skip had no alert; nothing told a session it had started in a stale checkout.
**What changed.** thoven-sync lets git decide and names the blocking files, alerts (macOS notification) after three stuck runs when a primary checkout is five or more behind, reports branches with commits on no remote, and logs a worktree line only when it changes. `bin/thoven-behind` computes the facts; `bin/thoven-statusline` shows a red "⚠ main ↓N behind GitHub · blocked by <file>" in Claude Code's status bar for a stale primary checkout; the `thoven-stale-checkout` SessionStart hook tells the session and blocks dispatch from it. Wired in `~/.claude/settings.json` (statusLine, SessionStart). Not done: an edit guard for the main checkouts, and a home for suppression pruning outside them.

## 2026-11-09 — agent-skills takes no PRs

> session · 2026-11-09 · 96e39a9f · correction · applied · seen 1

**What happened.** Andres: "agent skills should not have PRs that repo is internal idk why we would want PR our CI for skills". Eight agent-skills PRs (#164–#171) had opened in the days before, though the repo has no CI and the README already said "Do not open a PR".
**Why.** The law, which every session loads, described agent-skills PRs as routine ("an agent-skills PR is not held. It merges in the same pass"; the docs-only table row "like an agent-skills PR"), and the README was read only by sessions that opened it.
**What changed.** The law bullet now says agent-skills takes no PRs: commit the exact paths in a detached worktree at `origin/main` and push to `main`, then reinstall and sync. The two lines that treated its PRs as normal are gone. The README step and `thoven-email-system`'s "after its PR merges" match.

## 2026-11-08 — Undo rights need a file changed after the session started

**What happened.** The pre-#153 tracker left 43 of 60 session edit logs polluted: 451,533 lines, of which 11,687 named files changed after their session began. `thoven-guard-bash` granted `git restore`, `checkout --` and `stash push --` on any logged path, so a session could undo another pane's dirty file.
**Why.** The guard trusted the log's membership alone.
**What changed.** A logged path counts only when its file changed after the session's start marker (ten minutes' grace) or no longer exists. The logs were purged by the same rule; the pre-purge copies are in `/tmp/claude-thoven-edited-pre-purge-2026-11-08.tgz`.

---

## 2026-11-08 — The stop-time uncommitted check is retired

**What happened.** After the track-edits fix, Andres asked whether `thoven-uncommitted` was useful at all. Its record: 151 "keep" entries across 65 sessions, every one another pane's or builder's work in progress; four sessions were each asked about 4,000–16,000 files, 16,001 of one session's 16,048 older than the session itself.
**Why.** It inferred ownership from "a file changed while this session ran", which every peer pane's write satisfies in a shared tree. It protected nothing destructive; the guard's refusal of whole-tree stash, reset and clean does that.
**What changed.** The hook, its test and its stop entries are gone from all five harnesses; `install/common.py` `RETIRED_HOOKS` strips installed copies, and OpenCode's plugin is tracker-only (`thoven-track-edits.js`). The edit log stays for the guard's path-scoped undo.

---

## 2026-11-08 — A hook that runs on every call costs the same however old the session is

> reflect · 2026-11-08 · ef2a1ea6 · slow-hook · applied · seen 1

**What happened.** The laptop swapped 14 GB at load 25. After every shell call `thoven-track-edits` listed each named checkout's changed files and ran one `grep` per path against a session edit log of 24–27k lines. A substring test also counted `~/thoven/frontend-<tree>` as naming `~/thoven/frontend`, which held 14,770 untracked scratch files, and as naming the `~/thoven` root, a repo with 32,781 untracked files. Each call hit its 10 s hook timeout and was killed with the log half-written. `thoven-uncommitted` ran a git call per logged path (74 s on 2,000 lines), so the Stop gate was killed too and let those sessions stop unchecked.
**Why.** Per-path subprocess loops against state that only grows, and path matching by substring. Tests used a handful of paths, and nothing tested at the size or timeout the hooks really run at.
**What changed.** Both hooks do one batched pass: one `git status -z` per checkout, then one awk or Python set join. A checkout is named only by a whole path, and a path inside a nested checkout names that checkout, not its parent. Rules for any hook: it runs under macOS bash 3.2 (no associative arrays; a here-doc inside `<( )` is misread); never start a subprocess per item of a list that grows; `awk 'NR == FNR'` treats an empty first file's partner as seen, so use `FILENAME == ARGV[1]`; ship a test at tens of thousands of entries that must finish inside the hook's configured timeout (`THOVEN_CLAUDE_STATE` isolates state). Logs written before this change still carry wrongly charged paths, and `thoven-guard-bash` grants path-scoped undo from them. That is filed, not fixed here.

## 2026-10-22 — CI gates only PRs into main; backend-first needs backward compatibility; docs merge in the pass

> reflect · 2026-10-22 · 39a12a43 · 889d1f76 · d9f3ef92 · a010cb0c · 01a151d4 · broken-rule · applied · seen 4

**What happened.** #75's merge table said a ticket into an integration branch merges `--auto --squash`, "gated by the required CI check", but `ci.yml` in both repos runs only on PRs into `main` and `release/1.0`. Main hand-dispatched CI about 140 times and pushed about 60 throwaway `ci/*` branches. Backend #278 made `source_timezone` required and merged hours before the frontend that sends it, so staging refused every reschedule for six hours. Docs-only PRs waited for a merge question, and Andres said "just megre it now this is documentation" four times.
**Why.** The table described a gate that does not exist, Review order said backend-first with no compatibility condition, and the table had no docs row.
**What changed.** The law now says CI runs only on PRs into `main`: a ticket into an integration branch merges `--squash` on its verify block and verifier pass, and CI gates the landing. Docs-only PRs merge in the same pass. Backend-first holds only for a backward-compatible change. Andres chose this over turning CI on for integration branches.

## 2026-10-22 — zsh aborts on unmatched globs

> reflect · 2026-10-22 · d631 · c775 · tooling · applied · seen 2

**What happened.** About 24 commands this week died with `(eval):1: no matches found` on unquoted globs such as `grep --include=*.ts` and `ls dir*`; the reflect run that found it hit it too.
**Why.** The harness shell is zsh, where an unmatched glob is an error, not a literal.
**What changed.** `~/thoven/CLAUDE.md` (source `.workspace/CLAUDE-root.md`) Environment fact: quote glob arguments or use `rg -g`.

## 2026-10-22 — The merge method follows the PR's role; landed integration branches retire

> reflect · 2026-10-22 · 39a12a43 · 889d1f76 · ec30f47b · 93f7415c · broken-rule · applied · seen 3

**What happened.** On 10-15 Andres approved a plan that said "Ask Scheduling and the Portal to merge into main with a plain merge, not a squash." That ruling lived only in THV-1305's description, so the sessions that merged #256 (282 commits) and #318 (403 commits) squashed them. Later Private Lessons catch-ups traced conflicts to a 470-file commit with no THV id. On 10-19 he said the landed integration branch "should also likely be finally removed", and on 10-22 he asked "do we have a default between squash merging and normal merging".
**Why.** The law named one method for every PR into `main`, and said nothing about an integration branch's end of life. A ruling written only in a ticket never reaches the session that merges.
**What changed.** thoven-law.md "Branches and PRs": a table of merge method by PR role (ticket squashes; catch-up and integration landing use `--merge`), every merge go names source, target and method, and a landed integration branch retires (registry row and tree removed, follow-ups on `origin/main`). WORKFLOW.md "merge it" line mirrors it. A wrapper script was rejected: the registry lists a ticket branch as integration and misses Private Lessons, so it would pick the wrong method both ways.

## 2026-10-11 — A catch-up PR of main merges with --merge

> reflect · 2026-10-11 · memory:feedback_name_merge_direction · 889d1f76 · 93f7415c · correction · applied · seen 3

**What happened.** A command merged main into a branch cut from the Private Lessons integration branch to pick up fixes for red shards. Andres stopped it ("are you merging this feature into main? I never said I want that") and approved the catch-up once the direction was explained.
**Why.** A squash-merged catch-up loses the ancestry, so main no longer shows as merged into the integration branch.
**What changed.** thoven-law.md "Branches and PRs", held-PR bullet: a catch-up PR of `main` into an integration branch merges with `--merge`. Naming the direction and asking first is already andres-mode.

## 2026-10-09 — Fix owned debt on the branch; one grouped line for the rest

> reflect · 2026-10-09 · memory:feedback_fix_now_no_debt_tickets · correction · applied · seen 2

**What happened.** A triage audit listed items the scheduling session had noticed and left alone. Andres said "if you can handle them now and improve the architecture in the same session, or just triage or debug them instead of creating additional linear tickets and additional tech debt". PL0 then filed THV-1219..1230 for structural cleanup and he objected again.
**Why.** The law's Scope said "Neighbouring problems go into a new Linear issue", which contradicted fix-now and the later narrowing (fix-now covers the feature's own code; outside problems take one line in triage).
**What changed.** thoven-law.md "Scope" and `~/thoven/CLAUDE.md` "Scope" now say owned debt, bugs and smells are fixed on the branch in the same round, an outside problem gets one line in an existing grouped Linear issue, and a product call goes to Andres as a question (conflict C1).

## 2026-10-03 — agent-skills PRs merge in the same pass, then sync

> reflect · 2026-10-03 · memory:feedback_agent_skills_merge_directly · correction · applied · seen 1

**What happened.** THV-1065 (PR 14) sat held. Andres said "Just do it now and merge agent skills does not need this PR workflow for this." The same day, the THV-1047 full-suite block was found unsynced for days after its merge.
**Why.** The held-PR rule was written for product repos, and merging an `enforcement/` change does not update the harness copies.
**What changed.** thoven-law.md "Branches and PRs", held-PR bullet: an agent-skills PR is not held, merges in the same pass, then `enforcement/sync.sh --apply` runs until `sync.sh` reports every harness copy matches.

## 2026-10-01 — Show one real record before scoping a data defect

> reflect · 2026-10-01 · memory:feedback_evidence_before_ticket · correction · applied · seen 1

**What happened.** THV-991 C7 ("markdown in bios"). One critique line became a frontend stripper, a backend Done-when clause and then THV-1012. Andres asked "are you sure that's not just a seeding error?" Seeds were clean and the only markdown bio was our own test string. THV-1012 was canceled within the hour.
**Why.** A claim repeated through a critique, a ledger and a fixture read as evidence.
**What changed.** `~/thoven/CLAUDE.md` "Scope": before scoping a ticket or fix for a data defect, name one real record (environment, id) that shows it.

## 2026-09-27 — Unpack probes under tmp/<name>/ and delete by exact path

> reflect · 2026-09-27 · memory:feedback_no_glob_rm_worktree · broken-rule · applied · seen 1

**What happened.** THV-860 fix round 2. A `mkdir -p /tmp/x && cd /tmp/x && rm -rf * && unzip …` was denied because its target expanded to the shared worktree root.
**Why.** When the `cd` fails or the shell resets cwd, the glob runs at the worktree root, where other sessions hold work.
**What changed.** thoven-law.md "Shared worktrees": unpack probes under `tmp/<name>/` and delete them by exact path.

## 2026-09-20 — Skill content lives in the agent-skills source repo

> reflect · 2026-09-20 · memory:feedback_skill_content_lives_in_source_repo · skill-gap · applied · seen 2

**What happened.** WORKFLOW.md was moved into the installed workspace skill folder and never committed to agent-skills. The 2026-09-20 reinstall wiped it and left the `.workspace` symlinks dangling. The same loss happened on 2026-09-03 (agent-skills 7731fd5). Andres: "it should not get lost… it should be in its own [skill]."
**Why.** Installed copies are regenerated from the source repo on every reinstall.
**What changed.** `~/thoven/CLAUDE.md` "Skills" opens with: edit and commit skill files in `~/thoven/agent-skills/skills/`, then install.

## 2026-08-28 — Hold heavy runs when Andres says hold

> reflect · 2026-08-28 · memory:feedback_hold_heavy_tests_until_told · correction · applied · seen 1

**What happened.** Mid THV-250 closeout Andres said "Can you hold the vitest suit and playwright till after I have a call soon and my computer will crash", then "dont run the full suite pause heavy CPU and Memory bound tests untill I say".
**Why.** A full vitest run, a `next build` and Playwright together compete with a live call and have crashed the machine.
**What changed.** `~/thoven/CLAUDE.md` "Parallel load": when Andres says hold, stop the heavy jobs already running and run only targeted single-file tests, type-check and lint until he says go.

## 2026-08-06 — A pathspec commit undoes git rm --cached

> reflect · 2026-08-06 · memory:feedback_git_commit_pathspec_not_index_faithful · tooling · applied · seen 1

**What happened.** Removing a committed file that held production PII, `git rm --cached <file>` was followed by `git commit -F - -- .gitignore <file>`. The commit reported success and touched only `.gitignore`. The file was still on disk, so the pathspec re-added it. `git show --stat HEAD` showing one file was the tell.
**Why.** `git commit -- <paths>` commits the working-tree state of those paths, not the index.
**What changed.** thoven-law.md "Shared worktrees": to untrack or delete a file, `git rm --cached`, check the staged list, commit with no pathspec and confirm with `git ls-files --error-unmatch`.
