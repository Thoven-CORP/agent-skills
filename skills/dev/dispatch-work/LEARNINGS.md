# Learnings — dispatch-work

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-03 — Builders use main's server and prove work with light checks

> reflect · 2026-12-03 · 34b5a095 · ef2a1ea6 · broken-rule · applied · seen 2

**What happened.** At 20:31 Andres wrote "why is my computer so slow… check using cheaper tests". Five audits, a builder's `next dev -p 5000` and agent-browser Chrome were running on the laptop beside main's :3217 server. andres-mode LEARNINGS 2026-11-08 (ef2a1ea6) records the same load.
**Why.** standing.md told each builder to start a dev server on its own port, so every builder added a server and a browser on the laptop.
**What changed.** brief.md has a SERVER line: use main's running server, start none, prove work with a unit test, type-check and oxlint on the touched files, and send browser walks to the mini. standing.md keeps the once-per-build server for the mini only, and its laptop dev-server line now points at SERVER.

## 2026-12-03 — Every brief opens with STANDING, and builders commit each verified unit by path

> reflect · 2026-12-03 · 34b5a095 · skill-gap · applied · seen 1

**What happened.** Nine poteto-agent builders hit the 60-turn cap, several with nothing committed. Under the Linear hold, about 30 hand-written briefs dropped the STANDING line. At 21:53 a bare `git commit` swept another builder's 45 files into f16bd2849.
**Why.** Hand-written briefs skipped brief.md, so standing.md never loaded, and its "commit as you go, by exact path" left the commit form open.
**What changed.** The SKILL.md Pitfalls line on briefs now says one fix per builder, opening with the STANDING line. standing.md: commit each verified unit as it lands with `git commit -- <paths>`; an untrack commit stages and checks first. poteto-agent.md carries the same cadence (fix row in this run).

## 2026-12-02 — the PR body follows branches-and-prs "PR body"

> reflect · 2026-12-02 · 26f69803 · skill-gap · applied · seen 1

**What happened.** #848 and #650 merged with no evidence in their bodies, and Andres reviews from the Linear ticket's guided review, which shows the body.
**Why.** Step 5 said "open the PR" and nothing about its body.
**What changed.** Step 5 points at `branches-and-prs.md` "PR body", the one home for the template.

---

## 2026-12-02 — The brief copies the ticket's Workflow

> THV-2339 · 2026-12-02 · workflow-first briefs · applied · seen 1

**What happened.** Every brief opened with "load poteto-mode, playbook X" and told the builder to scan the skill index, so builders picked their own skills and nobody could check which ran.
**Why.** Andres decided that the workflow is decided once, when a ticket is cut, and written into the ticket (THV-2339).
**What changed.** Step 1 Ready needs a Workflow that passes `check-skill-routes.sh --workflow`. brief.md drops the playbook slot, embeds the Workflow word for word, then CHECK, then REPORT with Skills and Checks rows. skills.md is gone; standing.md says to load each skill the brief names at its step. review.md cites the CHECK lines and the fix round narrows the Workflow.

---

## 2026-11-30 — rulings reach the spec and Andres in plain words

> reflect · 2026-11-30 · 1c87b338 · correction · applied · seen 23

**What happened.** A pendulum. The 11-12 instructions rewrite answered a 22,138-word decisions log with literal rules (rulings quoted, exactly as wide as his words, logged verbatim), and the 11-09 and 11-27 budget cuts removed the brakes ("nothing is drawn until he says yes", stay in the current mode) while keeping the accelerators. Across 23 sessions his raw dictation landed in specs, tickets and briefs (1c87b338, 26f69803), his analogies were built literally (01a20a6a), engineering detail went to him as questions (1c87b338, 96ab14f6), and brainstorms turned into work (0ed692bc, 6b300bb1).
**Why.** The Pitfall wrote each chat ruling into the spec "in his words", a NEEDS_CONTEXT product call went to him "word for word", and the pending brief.md Pitfall blamed narrowing on main's words, so builders got his raw dictation ("His verbatim words:" in 26f69803 briefs).
**What changed.** The ruling Pitfall says plain words linked to its Log entry; a NEEDS_CONTEXT product call goes to Andres in plain words; the brief.md Pitfall keeps its pointer and drops the "main's words" clause. The brief points at the exit criteria, which carry the scope.

---

## 2026-11-30 — the close-out after a merge lives in babysit-pr

> reflect · 2026-11-30 · 6b300bb1 · skill-gap · applied · seen 8

**What happened.** After each merge Andres typed the close-out by hand: "Confirm THV-2070 and THV-1987 closed in Linear and reopen anything the merge wrongly closed" (6b300bb1), "Remove the worktree … since #814 merged" (d1fe6a9e), and the same in c5ac5aef, ba0d2e89, 987d2f5d, 5b933539, 015910a4 and 394e3ae6. babysit-pr was loaded in four of them.
**Why.** The babysit-pr override stopped when `pr-queue-wait` exited 0. §6 Close held these steps, but only for dispatched tickets.
**What changed.** The babysit-pr override (`enforcement/skill-overrides/babysit-pr.SKILL.md`) gained "After the merge": `workspace update merged`, reopen what the merge cascade-closed, `thoven-worktree remove` the PR's own tree, `thoven-branch-prune --delete`. §6 step 1 points at it and step 3 is gone.

---

## 2026-11-30 — follow-up and fix units go through brief.md

> reflect · 2026-11-30 · 1c87b338 · broken-rule · applied · seen 1

**What happened.** Main hand-wrote a builder prompt that narrowed the ruling "25 yes" to "the ask and teen faces" and left out the already-picked state. Andres: "how did it not pass I am confused, did we not spec it out." About 250 prompts in that session were hand-written against roughly 9 from the template.
**Why.** Step 2 says the filled brief is the prompt, but a small follow-up unit felt too small for it, and main restated the ruling in its own words.
**What changed.** A Pitfall: every follow-up and fix unit goes through brief.md, pointed at the ticket's exit criteria.

---

## 2026-11-30 — a batch Andres reports is grouped by cause before any fix

> reflect · 2026-11-30 · 1c87b338 · broken-rule · applied · seen 1

**What happened.** Andres hand-reported 35 findings and main fanned out fixes. Andres: "you're trying to paralyze not even understanding what is the root cause… group the 35". The architecture pass that followed told its explorers to skip what the fix tickets touched, which excluded the sign-up state machine: "/improve-codebase-architecture that would have caught again the intial state machine".
**Why.** review.md "Handling findings" groups a builder's findings by cause, and nothing routed a batch Andres reports through it. The architecture pass was scoped by churn.
**What changed.** A Pitfall: his batch goes through "Handling findings" before any fix dispatches, and a cause that is a module's shape gets an architecture pass over that flow before the fix round.

---

## 2026-11-28 — builders set up once, write no run files and leave wide suites to landing

> THV-2193 reconcile · 2026-11-28 · broken-rule · applied · seen 3

**What happened.** The THV-2193 diagnosis traced three costs to builder steps. First, a mini run took 8 to 15 minutes, mostly reseeding and a cold dev server, and the commit waited on it. Second, one build wrote 495 markdown files, so nobody trusted any single record and everything got verified again. Third, standing.md still told builders to rerun `bin/verify` mid-build. The THV-2198 rewrite fixed the verifier pane, the per-task eval and the sorted fix round, but not these three.
**Why.** The rewrite changed main's half of dispatch (review.md). standing.md and brief.md kept the evidence-folder and capture-per-criterion lines, and the bin/verify rerun.
**What changed.** standing.md: set up once per build and never wait on a mini run to commit. Builders run no `bin/verify` or whole suite. Results go in the REPORT and no run files are written. brief.md: the Eval row asks for a capture only when the criterion names one. The run log that replaces report files is THV-2217.

---

## 2026-11-23 — minor findings join the fix round; Noticed lines are sorted, not filed

> reflect · 2026-11-23 · e2ee8938 · broken-rule · applied · seen 1

**What happened.** On 2026-11-23 Andres decided "Own what you find" (Spec S19, S31, S32): "things that are like fixes and things that are found during review need to be either added as a sub-issue and worked on or just fixed". A sweep found about twenty skill lines that still taught filing instead. Here: close step 2 and review.md turned every minor finding and `Noticed` line into its own ticket with no fix round.
**Why.** The close step ran after the merge, so filing was the only move left.
**What changed.** review.md "Handling findings": one fix round carries minor findings too, main sorts each `Noticed` line into fix now, ask or propose, and a real finding left after the round is a sub-issue. Close step 2 reads those sub-issues back. brief.md's Noticed field says main sorts it. A new Pitfall points at review.md.

---

## 2026-11-23 — the tick stops false and repeated alerts

> reflect · 2026-11-23 · tick.log 2026-11-05..23 · broken-rule · applied · seen 1

**What happened.** 134 of 158 FROZEN alerts were panes waiting on their run on the Mac mini. LIMIT and SETTLED_NO_REPORT re-fired byte-identical bodies on each settle (one pane: LIMIT 16 times, one reset time). Leftover `ugrep` processes rode SETTLED_NO_REPORT as "still running".
**Why.** `tree_cpu` sums local CPU only, so a live `ssh thoven-mini-ssh` reads as idle. Alert dedup keyed on the settle episode, which is new every turn. `ugrep` was missing from `INFRA_RE`.
**What changed.** `tick.py`: FROZEN holds while `live_work` names an ssh to the mini (`procs.mini_ssh`, ssh names keep their destination past options). LIMIT and SETTLED_NO_REPORT fire again only when their body, timestamps aside, changes; a report or a cleared banner resets that memory. BLOCKED carries the dialog from the bottom of the screen. `procs.py`: `ugrep` is infrastructure. Closes the 2026-10 backlog's double alert and FROZEN-reads-CPU-only lines.

## 2026-11-23 — the verifier spawns on the final commit

> reflect · 2026-11-23 · verify-thv-1766-2 · verify-thv-1812 · broken-rule · applied · seen 2

**What happened.** `verify-thv-1766-2` and `verify-thv-1812` were spawned while fix commits were still landing, and each got about 13 "new commit, keep holding" messages; the 1812 case came after the 11-12 "review once" rewrite.
**Why.** review.md's Verifier brief started the pane on the builder's DONE and never tied it to a commit, so `<<head>>` was a moving target.
**What changed.** review.md, Verifier brief: `<<head>>` is the SHA of the dispatch's final commit, fix commits included, and the verifier or a capture pass starts only once that commit is on the branch.

## 2026-11-23 — the brief's FINISH names standing.md's before-DONE checks

> reflect · 2026-11-23 · build-thv-1665 · broken-rule · applied · seen 1

**What happened.** `build-thv-1665` went through three CI-red rounds on the guard, contract and OpenAPI checks.
**Why.** brief.md's FINISH line and its REPORT "Checks" row named only lint and type-check, contradicting standing.md's before-DONE bullet, so the brief taught the wrong finish.
**What changed.** brief.md: FINISH runs every before-DONE command standing.md names for the change, its guard, contract and api-types checks included, and the "Checks" row reports each with its pass line. The command list keeps its one home in standing.md.

## 2026-11-23 — parallel panes in one tree get named file owners

> reflect · 2026-11-23 · build-thv-1701 · build-thv-1702 · correction · applied · seen 1

**What happened.** The THV-1699 to THV-1702 panes in one shared tree collided over `globals.css`, `thoven-dialog.tsx` and the grey tokens, and main only found out afterwards.
**Why.** The brief's "Parallel panes" slot was not filled from the plan, so no pane knew who owned a shared file.
**What changed.** Pitfall: before spawning parallel panes in one tree, fill the slot from the plan and name one owning pane per shared file. The two `gh pr merge` pitfalls (2026-10-03, 2026-10-22) became one line to keep the cap at ten.

## 2026-11-12 — Linear moves the ticket; findings become tickets

**What changed.** DONE no longer moves a ticket to Ready: Linear sets In Review when the PR opens, Merged or Done on merge. Close reads the status back. A minor or `Noticed` finding is a `Follow-up` or `Tech debt` ticket, not a line in a grouped issue.
**Why.** Done now means in `main`, and follow-ups are tracked as tickets (Andres's picks, 2026-11-12).
**More.** `releases/2026-11-12-linear-system.md`

## 2026-11-12 — the ticket is the brief; one report; corrections edit in place

> session · 2026-11-12 · instructions rewrite · ruling · applied · seen 1

**What changed.** brief.md holds only who, where and how to report; the ticket is the spec. No HANDOFF: the pane reports once. Corrections and takeovers rewrite in place. review.md is one review. The snapshot carries the ticket description only, so main folds comment rulings into it before `dispatch snapshot`. **Why.** Briefs restated the ticket and grew by appending. Details: `archive/releases/2026-11-12-instructions-rewrite.md`.

## 2026-11-08 — review once on the final diff, one fix round, fresh agents, the page as the view

> session · 2026-11-08 · usage audit · ruling · applied · seen 1

**What happened.** The 2026-11-08 usage audit found about half of a dispatched ticket's cost after the builder's first DONE: code-review, thermo and deslop reran at the verifier, on every fix round and on every PR put to Andres, and any important finding opened another round up to three. About 16% of sampled findings were bugs a user hits; deslop's yield was nits, while thermo bug/security and interrogate caught real bugs. Leads sent new rounds to the same teammate (53% of top agents' cost came after the first follow-up), the 250K handoff could not fire because an agent cannot see its tokens, and shell `cat` of whole files was about 11% of subagent spend. Andres: "I like your one-pass tiered." "we should reduce Deslop to be more manual."
**Why.** review.md and the brief ran every review per round, the fix-round loop allowed three rounds, and nothing scoped a pane's reads or ended its life at DONE.
**What changed.** review.md: verifier step 4 is the PR review, run once on the PR's final diff: code-review, thermo-nuclear-review only on money, auth, personal data, migrations or 300+ lines, interrogate only on a contested design; deslop, no-comments, code-quality thermo and /thermos run when Andres asks. One fix round, critical and important only, in a fresh pane; minor and structural findings are a line in the follow-up ticket. brief.md: READ LIST and STOP WHEN fields, HANDOFF at about 150 tool calls or after a compaction, and a fix-round brief that spawns a fresh pane with the brief, rulings since and last REPORT. standing.md: read by section with `rg -n`; browser and Paper driving go to a Sonnet subagent. SKILL.md: the catch-up merge, evidence and close run with no go; status goes on the work-session page (andres-mode, Replies). Supersedes the review sizing of 2026-10-22, the trio rule of 2026-10-31 and the sharding of 2026-09-06.

## 2026-11-05 — the builder captures parity itself; CI no longer shoots it

> reflect · 2026-11-05 · e3582b3d · broken-rule · applied · seen 1

**What happened.** Frontend #575 (Nov 2) removed the CI Parity check ("remove CI parity"). The skill still sent builders and verifiers to "the Parity check on your PR", and the agent on e3582b3d leaned on that gate and never captured the Library row at 390 that its own ticket named.
**Why.** standing.md, brief.md, review.md and SKILL.md step 4 all pointed at a CI artifact that no longer exists, so nobody owned the capture.
**What changed.** standing.md Parity: the builder runs `scripts/verify/parity-run.mjs` behind the load gate as frontend `TESTING.md` shows, for every surface the ticket names, sibling rows included; an unmapped surface gets a 390 capture at the commit before the change. The grid rides in the REPORT, and brief.md (REPORT and fix round), review.md (Working if, verifier step 2) and SKILL.md step 4 read it there. The UI fix round's "commit only, main pushes" line existed so CI would re-shoot (2026-10-31 entry). That reason is gone; the general split (panes commit, main pushes) stands on main owning pushes, so the push wording is left for Andres to decide.

## 2026-11-05 — a pane's DONE carries the CHANGELOG line

> reflect · 2026-11-05 · fix-dep-22 · fix-thv-1558 · broken-rule · applied · seen 2

**What happened.** Two fix rounds (fix-dep-22, fix-thv-1558) existed only to add the CHANGELOG `[Unreleased]` line.
**Why.** The CHANGELOG rule sits in a "you are pushing" block, and panes only commit, so they never read it as theirs.
**What changed.** standing.md's Before-DONE line: every change carries a CHANGELOG `[Unreleased]` line, or the REPORT flags skip-changelog for main.

## 2026-11-05 — DONE with knip findings and a red direct-importer test

> reflect · 2026-11-05 · build-thv-1572 · broken-rule · applied · seen 1

**What happened.** build-thv-1572 reached DONE with two knip findings and a direct-importer test failing 4/12, though knip is already in standing.md.
**Why.** The pane ran its touched test files and stopped there; standing.md's Before-DONE line does not name direct importers' tests.
**What changed.** Logged. At seen 2, add "direct importers' tests by path" to standing.md's Before-DONE line.

## 2026-11-05 — a fix round ends by posting a REPORT entry

> reflect · 2026-11-05 · verify-thv-1577 · THV-1651 · broken-rule · applied · seen 2

**What happened.** Fix rounds ending "Report as before" or "message main the SHA" produced 10 SETTLED_NO_REPORT alerts on verify-thv-1577. THV-1651's rounds, ending "Post a REPORT entry… then message main", produced none.
**Why.** "Report as before" leaves the pane to recall a REPORT template from far back in its window, and "message main the SHA" skips the board entry.
**What changed.** The fix-round template in brief.md ends "Post a REPORT entry, then message main your status line", and its stale "Parity check re-shoots" line is gone.

## 2026-11-05 — a one-pane parent checkpoints at each child ticket

> reflect · 2026-11-05 · build-thv-1506 · build-thv-1577 · skill-gap · applied · seen 2

**What happened.** Parents dispatched as one pane handed off mid-ticket again and again: build-thv-1506 five times, build-thv-1577 five times.
**Why.** A whole parent in one pane reaches the token budget mid-child, with no natural place to stop.
**What changed.** SKILL.md step 1: a one-pane parent posts a REPORT at each child ticket before starting the next, so a planned handoff lands between tickets.


---

## 2026-11-03 — the TypeScript row named a skill a fresh builder could not load

> session · 2026-11-03 · state-brief-audit · correction · applied · seen 1

**What happened.** Andres saw briefs still sending `/typescript-best-practices` and read it as a skill that does not exist. Every recent brief's ACCESS line carried it.
**Why.** Its frontmatter sets `paths: ["**/*.ts", "**/*.tsx"]`, so Claude Code answers `Unknown skill` until the session reads a matching file in its project. A headless check printed `BEFORE: Unknown skill` and `AFTER: LOADED` around one `.ts` read. A builder loading ACCESS skills at its first turn, or main checking them from agent-skills, hit the error. It is the only installed skill with `paths`.
**What changed.** skills.md drops the row; the skill surfaces itself on the first `.ts` read. Two gated rows add `/state-brief` before the first edit and `/state-audit` before the first DONE, for stateful flows only.

---

## 2026-10-31 — a grill or product brief is in Linear before the pane brief

> reflect · 2026-10-31 · d041edf0 · correction · applied · seen 1

**What happened.** Andres asked dispatch to update Linear natively, including when the session had just run grill-with-docs or product-fundamentals.
**Why.** The brief could cite a chat ruling that Linear did not have yet, so the pane built from the conversation.
**What changed.** The workspace fixed-writes table runs in the same turn as the event. DECIDED IN CHAT cites the decision id.

## 2026-10-31 — cheap contract lanes run before DONE

> reflect · 2026-10-31 · 7c3d7896 · skill-gap · applied · seen 5

**What happened.** Panes reported DONE, then hosted CI failed on the contract manifest, OpenAPI types, the raw-id guard, and knip. One rubocop run passed `--except Thoven/NoRawIdFind`.
**Why.** DONE WHEN listed rubocop, specs, and type-check. `TESTING.md` already named the cheap lanes.
**What changed.** standing.md: before DONE, regenerate the contract manifest and frontend OpenAPI types, run `bin/ci fast` guards, contract, and schema, plus the OpenAPI-breaking check on a schema change. Frontend runs `api-types:check`, `contract-check`, and `knip` when exports change. The authorization cop runs with the other guards.

## 2026-10-31 — a brief names the shared primitive before it names a control

> reflect · 2026-10-31 · thv-918 · broken-rule · applied · seen 1

**What happened.** Main told a pane to use a pill for Refunded. The shipped control was a RadioGroupItem. The pane then hand-rolled controls the design system already had.
**Why.** DESIGN said "use the shared component where one exists" and the brief still named the wrong one.
**What changed.** The pitfall list is already past ten lines, so this is a step in snapshot-and-brief: before DESIGN names a control or a design value, run thoven-designer and name the shared primitive with one live call site.

## 2026-10-31 — main pushes a UI fix round and reads the parity grid

> reflect · 2026-10-31 · thv-918 · tooling · applied · seen 1

**What happened.** The fix-round brief told the pane to push, standing.md says panes only commit, and main reshot parity by hand for several rounds.
**Why.** The template contradicted the standing rule.
**What changed.** The fix-round brief says commit only. When a UI fix round reports, main pushes and reads the Parity grid.

## 2026-10-31 — a review names which of thermos and deslop ran

> reflect · 2026-10-31 · 14531ef9 · broken-rule · applied · seen 1

**What happened.** Andres: "it seems like we did not find any reviews from /thermos or /deslop. if you did not invoke those invoke those next."
**Why.** review.md runs both, and the synthesis did not say which had run.
**What changed.** Logged. At seen 2 the verifier report carries one row per review skill, with its finding count.

## 2026-10-31 — the pane gets "Invoke <skill> to start" and the brief inline

> session · 2026-10-31 · 01a169a1 · correction · applied · seen 1

**What happened.** A replacement builder for THV-1506 got a brief whose takeover line said "Run
/takeover in place". The pane loaded `/takeover` instead of poteto-mode and ended its turn without
building. Andres: start the pane with "Invoke poteto-mode to start" and paste the brief as text
instead of pointing at a file.

**Why.** A skill named anywhere in the brief competes with the opening skill, and a path the pane
has to open is one more step that can go wrong.

**How to apply.** `dispatch spawn` sends `Invoke <first line> to start.` and the rest of the brief
inline. A takeover changes the opening line to `/poteto-mode session-pickup` and never names
`/takeover`. Smoke-tested 2026-10-31: a Sonnet pane invoked poteto-mode with the Skill tool first and
read its task from the prompt.

## 2026-10-31 — a dispatched pane opens beside main, not in a new window

> session · 2026-10-31 · 01a169a1 · correction · applied · seen 1

**What happened.** Andres asked for THV-1436 to open "in a new pane in rex instead of a whole new
tab" and said dispatch should do that by default. `dispatch spawn` opened a Rex window or herdr tab
per ticket unless `--split-of` was given.

**Why.** Andres watches the builder from main's window. A separate window hides it.

**How to apply.** `dispatch spawn` now splits the pane it runs in by default. `--split-of <pane>`
splits another pane, and `--tab` brings back the separate window. Layout and step 3 say so.

---

## 2026-10-26 — load the skill explicitly in each harness, then prove execution

> session · 2026-10-26 · 01a1797d · correction · applied · seen 1

**What happened.** Andres noted that a subagent's opening `/poteto-mode` line is plain text,
then asked to fix dispatch for both Codex and Claude Code. He also corrected the proposed skills
table and asked to preserve pstack's native playbooks. A comparison with cursor/plugins at
`9e88dad267e8991d26a6debc0db0d943d437104b` found 21 of 23 installed playbooks identical. The other
two changed skill names only. The earlier builder had loaded poteto-mode but still skipped steps,
so missing invocation cannot explain every execution failure.

**Why.** FIRST TURN opened a playbook without first loading its owning skill. The brief also
prescribed Claude Code's Skill tool for Codex. Low invocation counts had been treated as a reason
to remove skills Andres wanted, instead of evidence that their routing needed work.

**What changed.** brief.md loads poteto-mode through the Skill tool in Claude Code or a full
SKILL.md read in Codex before implementation. Both follow the installed native playbook and its
own skip allowances. The report and review require loading evidence and the work each routed
skill produced. The subagent path keeps the filled brief and preserves product questions for
main. The blanket verification skip gives way to targeted evidence on the matching surface.
skills.md restores `/verify-this`, `/transitions-dev` and `/interface-craft`, adds
`/vercel-react-best-practices`, `/typescript-best-practices`, `/better-accessibility`,
`/thoven-branding`, `/blast-radius` and `/doc-freshness`, and keeps `/test-audit` and `/better-ui`.
Motion implementation and review have separate moments. The API-design row names the installed
`/api-designer` skill instead of an unavailable agent. `/verify` runs targeted checks per ticket;
full `bin/verify` runs on Andres's request or once at the parent before integration into `main`.
The earlier transcript counts remain historical observations, not the skill-selection policy.

## 2026-10-26 — a subagent builder gets the brief verbatim and prints its playbook steps first

> session · 2026-10-26 · 14531ef9 · correction · applied · seen 1

**What happened.** Andres asked for subagents instead of panes on PL6 slice 1 (THV-1463). Main wrote the subagent's prompt by hand instead of passing the brief, so the FIRST TURN line became "copy its steps into your task list". The builder loaded poteto-mode and read `playbooks/feature.md`, then printed no step list, skipped `how` and `architect` with no skip line, and its transcript held 3 text lines in 90+ tool calls. It did run `/thoven-coppa-vpc-contracts`, `/safe-migrate` (both Thoven-CORP/agent-skills) and `/tdd` (pstack, cursor/plugins). Andres: "it should just use poteto mode" and "I thought we had fixed dispatch work".
**Why.** The 10-24 fix lives in brief.md's FIRST TURN, and dispatch-work had no subagent path, so a hand-written prompt bypassed it. A task list inside a subagent is invisible, so nobody could check it.
Andres then asked that a builder run poteto-mode as fully as the parent does and for an audit of skills.md. Across 58 builder transcripts (first message `/poteto-mode … THV-n`, Oct 10 to 26): 36 opened a playbook file, none printed a step list or wrote a "skip:" line, 4 ran `/how` or `/architect`, 20 ran `/deslop` and 7 `/no-comments`. Of the 19 table skills, 8 ran in no transcript (`/design-to-production`, `/pick-ui-library`, `/interface-craft`, `/transitions-dev`, `/qa-flow`, `/playwright-expert`, `/render-cli`, `/why`), and 2 ran once (`/typescript-best-practices`, `/verify-this`). The "cannot load" section was stale: `/blast-radius`, `/test-master` and `/typescript-best-practices` no longer set `disable-model-invocation`.
**What changed.** brief.md: FIRST TURN prints the step list as the first message and runs every step as the parent does, `how` and `architect` included; the REPORT gains a Playbook row; the skills line leaves every non-ACCESS skill to poteto-mode's routing. review.md: a missing or partial Playbook row is a finding. skills.md: poteto-mode owns the process; the table keeps the 11 moments that fired or that Thoven work needs (`/test-audit` added, per root CLAUDE.md); the 10 rare ones and the stale section are gone. SKILL.md step 3: a subagent builder gets the filled brief verbatim from its `/poteto-mode` line on a `general-purpose` agent, with only the reporting changes a subagent needs.

## 2026-10-25 — the full bin/verify runs on request or at the parent, not per ticket

> session · 2026-10-25 · c6bb2950 · correction · applied · seen 1

**What happened.** Hours after "once per ticket" shipped, Andres: "I don't think the full verify should run once per ticket, isn't that excessive… shouldn't the verify maybe full run when I ask for it or the parent calls for it." The week's numbers back him: 415 runs, 1,399+ min on the Mac, while the agents' own test runs were already path-scoped.
**Why.** `bin/verify` was the per-ticket evidence format, so every ticket paid for its build, browser, knip and fixture rows whatever the diff was.
**What changed.** Standing from now. A ticket's evidence is its targeted checks: lint, type-check, touched and direct-importer test files by path, and parity on a UI ticket through `scripts/verify/parity-run.mjs`, each command pasted with its pass line. CI runs on the PR. The full `bin/verify` (with `--mutation` on logic) runs only when Andres asks, or once at the parent, before the integration PR into `main`. verify, andres-mode, dispatch-work (brief, review, standing, the DONE table), the law and root CLAUDE.md all say so.

## 2026-10-25 — bin/verify runs once per ticket; no final run, no verifier rerun

> session · 2026-10-25 · c6bb2950 · correction · applied · seen 1

**What happened.** Andres: "I changed one sidebar component and it literally ran the full test. When it ran some fixes that it found, it ran another full suite end to end and then it ran another one." Read-only mapping found up to three `bin/verify` runs per ticket: the builder's at DONE, a "final" run that review.md asked for after fix rounds, and the verifier's own run on a stale receipt. verify steps 4 and 6 also told agents to run `vitest related`, `next build` and `bin/ci fast` by hand, which step 7 then ran again as rows.
**Why.** brief.md, review.md and verify each named a different number of runs, and every run starts from scratch.
**What changed.** verify: steps 4 and 6 are rows of step 7 and never run by hand as well; the whole suite, e2e and repeat sweeps are CI's; no rerun after a fix round or for the verifier. brief.md: once per ticket, no final run. review.md: cite the builder's block; a fix round proves itself with the tests that cover its files; the verifier never runs `bin/verify`. Still open: the `related` row's fallback runs transitive `vitest related` when no direct test exists, and the CI and push-hook changes.

## 2026-10-25 — two heavy builders at once; rex timeouts mean overload

> reflect · 2026-10-25 · 39a12a43 · 7c3d7896 · 2026-11-05 · broken-rule · applied · seen 3

**What happened.** On 10-23, four builders (THV-1383 to 1386) spawned together, and Claude Code killed 1383 at about 70 MB free. On 10-25 main asked Andres about the usage limit and about load 14 in one question. He answered "We are not out of claude", and three panes spawned at load 14 against the load-10 rule. Five builders then ran together, three panes raised TICK_ERROR "rex call timed out after 20s" at once, Andres posted HOLD, and all five hit LIMIT within seconds of it. THV-1379 ran for 4h26m. The TICK_ERROR row told main to blame the backend.
**Why.** The 2026-10-11 Pitfall checked disk and memory once, at spawn, and could not see the load the panes add later. An answer to a bundled question was read as clearing both risks.
**What changed.** The Pitfall now allows at most two heavy builders at once, staggers the rest, and re-reads disk, memory and load before each spawn. It also keeps the standing rule on any risk the answer did not settle. TICK_ERROR on several panes together now means overload, so prune or hold first. Backlog: tick's LIMIT/SETTLED_NO_REPORT double alert and FROZEN reading CPU only (both closed 2026-11-23, see that entry), and a `dispatch hold` state. 2026-11-05: 18 LIMIT alerts on 10-31 came from 3 to 5 Opus panes across three main sessions, and the Mac swapped (8.2 of 9.2 GB), because each main counted only its own panes. The Pitfall now caps heavy builders across every main session on this Mac, counted from the live process list before each spawn. Seen 3.

## 2026-10-25 — the brief carries the paired backend tree and a targeted Done-when

> reflect · 2026-10-25 · 8be42328 · 7c3d7896 · 39a12a43 · skill-gap · applied · seen 2

**What happened.** Main typed `THOVEN_BACKEND_PATH=… NEXT_PUBLIC_API_BASE_URL=…` into fix rounds by hand (THV-1207, THV-1401), because without them the frontend fixture rows come back BLOCKED (`scripts/verify/diff.mjs`: "THOVEN_BACKEND_PATH is required"). Separately, the ticket's Done-when, copied in verbatim, brought full acceptance sweeps into first passes, and main had to send "GO, targeted (Andres, Oct 25): run the smallest set that proves this diff. Skip the full acceptance sweep."
**Why.** DONE WHEN said "verbatim or by pointer" and named no environment for a two-repo verify, so the once-and-targeted rule of 2026-10-24 lost to the ticket's own list.
**What changed.** brief.md DONE WHEN points at the ticket's Done-when. Live lanes, perf and repeat parity run only where no unit or request spec covers the line, and the rest are listed as SKIPPED. A frontend `bin/verify` on a two-repo ticket runs with the paired backend tree and API URL. Later the same day the per-ticket `bin/verify` was dropped, so the env line went with it; the fixture rows run in the full verify at the parent.

## 2026-10-25 — a verify blocked by a moving main merges once

> reflect · 2026-10-25 · 8be42328 · skill-gap · applied · seen 1

**What happened.** A builder's `bin/verify` came back BLOCKED because `origin/main` moved, and it was on its second merge when main said "If main moves again during this run, do not merge again. Report the block as it comes back… and name the main SHA you merged."
**Why.** Nothing told a pane when to stop chasing main.
**What changed.** A step in standing.md says to merge once and rerun once. A second move is reported as it came back, with every row and the base SHA. It went into standing.md rather than the Pitfalls because Pitfalls is at its ten-line cap and panes read standing.md.

## 2026-10-24 — full checks run once, fix rounds run targeted tests

> session · 2026-10-24 · 7c3d7896 · 09ad9b3a · 6c77d189 · correction · applied · seen 1

**What happened.** THV-1401's frontend `bin/verify` started at least 6 times across one build and two fix rounds (evidence `fe-verify*.log`, about 4.5 min wall each, measured at 8c660e63b), and low memory killed 2 of them. The verifier also reran `--mutation` in both repos, about 22 min in the background. Main's fix-round messages asked for `bin/verify` each round, against the fix-round template's "re-run the tests that cover each fix". The builder never invoked /tdd, /deslop or /no-comments through the Skill tool. The verifier ran thermos, deslop and code-review as subagents. Andres: "i think we need smarter testing not full mutation sweets every time and we jsut need proper invocation of potetomode and the rother skills".
**Why.** Neither the brief nor the review steps said where the full run belongs, so each round defaulted to it. The mutation step told the verifier to rerun rather than cite. Skill moments lived only in ACCESS, which the builder read as optional.
**What changed.** brief.md DONE WHEN: `bin/verify` once per repo at first DONE (with `--mutation` on logic in `lib/`, a service or a model), never in fix rounds, and e2e or browser tests as the one covering spec. It names /tdd at each seam and leaves /deslop and /no-comments to poteto-mode's playbook, and the REPORT gains a Skills row. The `/security-review` row comes out of skills.md (Andres: the review set is /thermo-nuclear-code-quality-review, /deslop and /mattpocock-skills:code-review; bug and security review stays in the verifier's thermos). The fix-round brief runs only the covering files plus typecheck and lint, and /deslops the fix diff. review.md: the verifier cites the builder's mutation row instead of sweeping, and round 2+ runs the fix diff's tests plus /thermo-nuclear-code-quality-review, /deslop and /mattpocock-skills:code-review on the fix diff. Main asks for one final `bin/verify` at the PR head when fixes landed after the block.

## 2026-10-24 — the brief makes the builder open its playbook first

> session · 2026-10-24 · 7c3d7896 · 09ad9b3a · correction · applied · seen 1

**What happened.** On THV-1401 (PL5-S0) the builder launched with `/poteto-mode Feature THV-1401 ...`, so the skill loaded, but it never opened `playbooks/feature.md`, made no task list, ran no `/tdd` or `/thoven-designer`, and committed backend code. Its only Skill calls were 2 `/security-review` runs. Andres: "dispatch did not run poteto mode i never saw the skill incokcation".
**Why.** Loading poteto-mode tells the agent to copy the matched playbook's steps, but the brief that follows is long and concrete, and the builder went straight to building from it.
**What changed.** brief.md gains a FIRST TURN line under DISPATCH: open the named playbook and copy its steps verbatim into the task list before any other work, done when every step is listed. No Pitfall line, because every brief carries it.

## 2026-10-22 — spawn sends the brief's skill line, so poteto-mode loads

> session · 2026-10-22 · 1509cf8d · 3dfd2928 · tooling · applied · seen 1

**What happened.** On THV-1368 (Design System, floating scale S3b) the resumed builder pane ran without poteto-mode. Its brief opened with `/poteto-mode feature THV-1368 ...`, and Andres asked why the dispatched prompt did not start with it. Seven earlier builder and verifier panes in the same run loaded the skill only because each chose to invoke it after reading the brief.
**Why.** `dispatch spawn` launched every pane with the fixed prompt `Read and follow your brief: <path>`. A slash command fires only from the prompt the CLI receives. Inside the brief file it is text.
**What changed.** Spawn takes the brief's first non-blank line, refuses a brief whose first line is not a skill line (`/name` or `$name`), and launches with `<skill line> Read and follow your brief: <path>` on one line, which also suits Devin. A headless `claude -p '/bro ... Read and follow your brief: /dev/null'` expanded the skill with the rest as its arguments. Two new `test_cli` cases, an empty brief among the refusals, fail on the old `cli.py`. brief.md says spawn sends the line. No Pitfall line: the script enforces it.

## 2026-10-22 — dispatch v2: peer messages, a Project board, a tick watcher, brief v2

> grill · 2026-10-22 · 708bf6f4 · tooling · applied · seen 7

**What happened.** Fourteen days of main sessions showed the loop failing at every handoff.
- The watcher exited 432 times on HEARTBEAT against 95 real events.
- 13 prompts sat unsubmitted.
- Reports typed into main bounced off its dialogs, and builders retried them 30-60 times.
- 5 panes could not read their Linear spec, because Codex and expired auth answer UNAUTHORIZED.
- About 8 rounds of addenda arrived after dispatch. Some landed after DONE, and one reversed the last.

The brief research (about 30 incidents) found builders already asked, about 11 times, but the answers arrived late. It also found main's guesses written into briefs as if they were rulings.
**Why.** Herdr inferred agent state from the screen, so watching meant polling and hashing. Reports and corrections travelled by typing into a TUI that has no addressing and no turn boundary. The spec lived where some panes cannot read. Rules main already held went out one addendum at a time.
**What changed.**
- `scripts/dispatch` replaces `send.sh`, `label.sh` and `watch.sh`, and detects Rex or herdr.
- Builders and main talk by Claude peer message, which reaches a busy session between tool calls. Every report, question, answer, correction and alert is also an entry on the Project board at `~/.local/state/thoven/dispatch/<project>/`.
- A launchd `dispatch tick` watches every registered pane and posts an alert only when something is wrong. Main arms one Monitor on `dispatch watch` and never polls.
- `dispatch snapshot` saves the ticket and parent decisions for the pane.
- Brief v2 carries every rule up front, scoped to the pane's files, and labels each chat call "Andres", "main recommends" or "guess". Its process rules moved to `references/standing.md`.
- The verifier sees only the snapshot, the builder's REPORT entry and the diff.
- The cockpit is dropped from this skill.

## 2026-10-22 — watcher and send lessons move into the scripts

> reflect · 2026-10-22 · 39a12a43 · d9f3ef92 · 889d1f76 · a010cb0c · 93f7415c · tooling · applied · seen 5

**What happened.** The deep reflect pass wrote three watcher lessons into step 4 as prose: re-arm heartbeats silently, replace a killed watcher with `herdr agent wait`, read the out/ inbox on every wake. Prose about a script's behaviour is the symptom. `watch.sh` itself exited every 9 minutes on HEARTBEAT, and FROZEN could not fire: `BEAT_MIN` 9 was below `FREEZE_MIN` 10, the `watch.$$` state died with each run, and the agent's ticking turn timer changed the screen hash. A pane sat stuck for 77 minutes. `send.sh` gave up on `agent_prompt_stalled` when one Enter would have submitted the prompt (13 times in 5 sessions).
**Why.** Each wake-up rule depended on main remembering it, and the script disagreed with the rule.
**What changed.** `watch.sh` has no heartbeat. It keeps per-pane state in `$TMPDIR/dispatch/watch/` across re-arms, replaces an older watcher on the same panes, drops the turn-timer line and digits from the hash, and restarts the freeze clock after a FROZEN report. `send.sh` presses Enter once on a stalled prompt. `scripts/watch-test.sh` covers each behaviour against a fake herdr; 5 of its 9 cases fail on the old scripts. Step 4 lost its prose. `herdr agent wait` was dropped as the fallback because the cockpit recognises a watcher only by `watch.sh` and the bare wait sees neither a freeze nor a gone pane. An INBOX exit was built and removed: `$TMPDIR/dispatch/out/` is shared by every main and herdr's verify plugin, and the cockpit already names undelivered reports per row.

## 2026-10-22 — the delivery loop: quiet heartbeats, limits, inbox, close-out, review sizing

> reflect · 2026-10-22 · 39a12a43 · 889d1f76 · d9f3ef92 · a010cb0c · 19da0b54 · ec30f47b · c132eb65 · 79269fdf · 02cf7024 · d0d40add · 636cedec · f60a27f9 · 93f7415c · 7c3d7896 · 14531ef9 · 2222bb7a · 389b9590 · broken-rule · applied · seen 11

**What happened.** A 14-day deep pass over main sessions found the loop leaking at every handoff. Heartbeat exits outnumbered real events about 4.5 to 1, and each forced a line to Andres ("Is this even that important?"). A watcher killed for memory stayed dead ("rearm and check if the pane froze"). Panes stopped at usage limits until Andres said "limits should be back" (5 sessions). Builder reports failed with `agent_blocked` while main sat at a dialog, and builders looped 30-60 retries; nothing read the out/ inbox. Linear looked stale ("Why is linear not updated I am so confused"). Close-out left trees, databases and branches for Andres to ask about in 7 sessions. He asked about 20 times for /thermos and /deslop on PRs with no verifier pane. Tickets ran 8-14 fix rounds on an undefined severity scale. On THV-1355 he saw the page only after two verifier passes, and his notes reopened it. Old integration branches' pre-push hooks pushed panes to `--no-verify`. `gh pr merge` exited nonzero after good merges.
**Why.** Step 4 told main to report every wake and never said how to recover a killed watcher, a usage limit or a failed report. Step 6 said "Done means merged and a user can reach it", which clashed with Done on an integration branch. review.md named no severity scale and ran code-quality thermo only on big diffs.
**What changed.** Step 4: heartbeats re-arm silently; a killed watcher is replaced by `herdr agent wait` (Andres: herdr's own wait is lighter); a usage-limit row; the out/ inbox read on every wake; brief.md REPORT says stop, never loop. Linear section: every merge or Done report ends with the pending Linear writes as a go. Step 1: offer a catch-up merge when the branch's hooks differ from main. Step 6: Done means merged into its target, integration branch or main (Andres: "Done on an integration branch should also mean done"), and the report says where it lives; close-out removes the ticket's own tree and merged branches. review.md: severity defined; thermo sized to the diff (code-quality under ~300 lines in one module, /thermos above, sharded past ~1k), Matt Pocock's /code-review, and every PR put to Andres gets the trio. Pitfalls: show UI at first DONE; read back the PR after every merge. 2026-10-31: when main's own limit resets, step 4 runs status on every pane and `git status --short` in each tree. A file is re-applied only when that status names it. Seen 11.

## 2026-10-22 — corrections to a busy pane go as a brief file, never a typed follow-up

> reflect · 2026-10-22 · memory:project_codex_queued_addendum_lands_late · d9f3ef92 · broken-rule · applied · seen 2

**What happened.** On 10-09 two spec addenda queued into running Codex panes landed after both panes reported DONE, and the verifier had to be held. On 10-16 main typed two addenda into the THV-1303 pane and Andres said "ensure these fixes are being verified and run correctly instead of prompting in the same pane. I want to keep track."
**Why.** The lesson lived only in a Claude memory, which panes and Codex never read, and step 4 had no rule for how a correction reaches a working pane.
**What changed.** Step 4: a fix round or binding correction is written to a file and sent with `scripts/send.sh`, after `esc` on a working pane, and the verifier waits until the pane has answered it.

## 2026-10-13 — a route change runs the repo-wide guard tests

> reflect · 2026-10-13 · memory:feedback_briefs_run_repo_guard_tests · skill-gap · applied · seen 1

**What happened.** THV-1290 (Practice tab) was green on every per-file run and on the checks job,
then integration CI failed on the icon tier scan, the mail link routes test and the route list. A
CI fix round followed.
**Why.** Those tests read the whole repo, not the touched file, so per-file runs never select them.
**What changed.** Since THV-1334, `bin/verify` runs the design scans (icon tier included) on a
component or token diff, the route list on a new page, and the related browser tests. The one gap
left was the mail link routes test. Step edit in `references/brief.md` DONE WHEN: run
the frontend mail link routes test on a diff that adds or moves a route.

---

## 2026-10-13 — a fix keeps the viewports that already work

> reflect · 2026-10-13 · memory:feedback_fixes_keep_working_viewports · skill-gap · applied · seen 1

**What happened.** Scoping the THV-1187 Phase 3 S3 QA fixes, Andres asked that the hidden info
"does not break the UI by causing typography resizing, component frames being painted and shaped
differently especially in the viewports that it already works".
**Why.** The fix-round brief named the findings and nothing about copy, components or the screens
around the fix.
**What changed.** Step edit in `references/brief.md` fix-round brief: copy follows the lexicon,
focus and accessibility fixes use the existing Thoven components, and a UI fix captures each
touched state at 1440 and 390 before and after. A change beyond the fixed element is a defect.

---

## 2026-10-12 — dev servers stay outside the load gate

> reflect · 2026-10-12 · memory:feedback_dev_server_no_gate_slot · tooling · applied · seen 2

**What happened.** In THV-1289 a gated `pnpm run dev` held a gate slot for its whole life, and
another pane's type-check waited 1500 seconds and gave up. THV-1288 had two servers holding both
slots for 35 minutes.
**Why.** The gate is built for one-shot jobs. A server never exits, so it never frees its slot.
**What changed.** Step edit in `references/brief.md` STANDING, a new Dev server line: start the dev
server and `rails s` plain or through the load gate with `--check-only`.

---

## 2026-10-11 — minor fixes reuse a tree

> reflect · 2026-10-11 · memory:feedback_no_worktrees_for_minor_fixes · correction · applied · seen 2

**What happened.** After a reboot Andres said "be more careful about space and memory by not adding
every single worktree for minor fixes for this specific branch". The scope was widened on 10-19 to
fix rounds, CI fixes, review passes and UI fix passes.
**Why.** Each frontend worktree carries about 1.5 GB of node_modules, and parity dev servers leave
`.next-parity-*` folders of about 200 MB behind.
**What changed.** A Pitfall line gives minor work a clean existing tree and checks disk and memory
before heavy panes. Step edit in `references/brief.md` STANDING Dev server: own port, delete the
`.next-*` folder on stop, never commit the tsconfig.json include `next dev` adds.

---

## 2026-10-10 — the reply address comes from the environment

> reflect · 2026-10-10 · memory:feedback_reply_address_from_env · broken-rule · applied · seen 2

**What happened.** The THV-1210 fix briefs hard-coded `w6F:p1`, a pane id carried over from a
compaction summary. That pane belonged to another live session, the reports went there, and Andres
pasted them into main by hand. The same day a THV-1216 brief named a pane that no longer existed.
**Why.** The brief bypassed the `{{MAIN_PANE}}` placeholder that `scripts/send.sh` fills from
`$HERDR_PANE_ID`.
**What changed.** A Pitfall line keeps the placeholder and checks the reply address `scripts/send.sh`
prints against `echo $HERDR_PANE_ID`.

---

## 2026-10-10 — panes run Claude Code with auto permission mode

> reflect · 2026-10-10 · memory:feedback_claude_panes_not_droid · correction · applied · seen 1

**What happened.** Droid hit its 5-hour usage limit partway through the THV-1210 fix round and left
35 files uncommitted. A Claude pane finished it cleanly. Andres: "lets run the panes using claude
code again instead of droid". Starting a pane with `--dangerously-skip-permissions` from main is
blocked by the auto-mode classifier.
**Why.** `config/agents.toml` still launched Claude with the bypass flag, and tiers 1, 3 and 5 ran
Codex and tier 4 ran Droid. andres-mode says Codex runs only when Andres asks for it by name.
**What changed.** `config/agents.toml` `[cli.claude]` launches with `--permission-mode auto`, and
every tier runs Claude Code on Opus 5.5 (tier 1 xhigh, tiers 2 and 3 high, tiers 4 and 5 medium).
The Codex, Devin, Cursor and Droid blocks stay as named opt-ins. `references/agents.md` Tiers and
Launch lines say so, and SKILL.md step 3.3 starts the agent from `agents.py launch-line`.

---

## 2026-10-10 — the brief lists every screen and state, async ones included

> reflect · 2026-10-10 · memory:feedback_ui_parity_gate · skill-gap · applied · seen 1

**What happened.** THV-1216 shipped a practice room whose header and async states copied the
prototype instead of the design system. Andres: "the built does not even follow the thoven design
system for async states".
**Why.** The brief said "match the prototype's states", so the pane took state treatments from the
prototype. The review compared only the slice's own card.
**What changed.** Step edit in `references/brief.md` DESIGN: main lists every screen and state the
frames show, async states included, and loading, empty, error and pressed states take their
treatment from the frontend async-states and buttons design docs. The parity row, the
screenshots to Linear and the skill moments were already in the brief and `references/skills.md`.

---

## 2026-10-09 — the board frame beats the written flow

> reflect · 2026-10-09 · memory:feedback_board_frame_beats_written_flow · correction · applied · seen 1

**What happened.** THV-1196's ticket and parent ruling 30 said the intro follow-up asks a question
before opening the editor. The board frame shows the empty editor straight away. Main recommended
the question because the ruling was newer. Andres: "We should have the TLdraw frame build out that
is the design".
**Why.** Pre-dispatch spec parity compared the ticket only against parent rulings, never against
the frames.
**What changed.** A Pitfall line compares the ticket's flow wording with its named frames before
dispatch, and fixes the ruling and ticket to match the frame. Rulings still govern what a frame
cannot show, such as data, timing and asked-once rules.

---

## 2026-10-09 — brief rules are read literally

> reflect · 2026-10-09 · memory:feedback_brief_rules_scope_literal · skill-gap · applied · seen 1

**What happened.** The THV-1197 brief said "Keep every file you touch under 1000 lines". The pane
compacted both contract manifests to one-line JSON, changed the manifest generator, deleted route
headings to bring routes.rb to 999 lines and added file-size cap tests. It also stopped on a
literal "every production hunk red" gate that coupled extractions could not meet. Undoing it cost
a fix round.
**Why.** Panes follow every brief rule to the letter, so an unscoped rule reaches files it was
never meant for.
**What changed.** A Pitfall line scopes size and gate rules to the code the pane writes and exempts
generated artifacts, manifests, routes.rb and files already over the limit.

---

## 2026-10-03 — re-read the ticket's comments before merging

> reflect · 2026-10-03 · memory:feedback_reread_ticket_comments_before_merge · broken-rule · applied · seen 1

**What happened.** PR 11 (THV-1047) merged about 30 minutes after Andres posted a binding ruling on
the ticket from another session. The fix needed THV-1064 and PR 13.
**Why.** Parallel sessions post rulings into each other's tickets. The PR description and main's
context were older than the ruling.
**What changed.** A Pitfall line lists the ticket's Linear comments right before `gh pr merge`; a
newer ruling holds the merge until the diff applies it.

---

## 2026-10-01 — apply a visual correction literally, in main

> reflect · 2026-10-01 · memory:feedback_apply_design_corrections_literally · correction · applied · seen 1

**What happened.** In the marketplace polish (THV-991) Andres asked for a neutral 3D button with a
duotone bulb, and it became a plain text link. The separator gaps were claimed equal, not measured.
He had to repeat himself and said main "didn't listen". He also said panes and builder subagents
are for big builds, not small edits.
**Why.** The correction was reinterpreted instead of applied, and small edits were routed through
heavier machinery.
**What changed.** A Pitfall line dispatches multi-file feature builds only and has main make a small
visual correction itself, as worded, measured by computed style and geometry.

---

## 2026-09-27 — no proto questions during a build

> reflect · 2026-09-27 · memory:feedback_no_proto_questions_during_build · correction · applied · seen 1

**What happened.** Mid Materials v3 build, main asked whether a homework card in the D1 (THV-863)
proto should be compact at 1440. Andres: "what are we talking about here ... how does this relate to
the library and why am I seeing prototypes still we should be implementing".
**Why.** In a build phase he measures progress by shipped components. A proto layout question reads
as drift, and it did not say how it connected to the feature.
**What changed.** A Pitfall line settles proto edge cases by the rule already set, records it in
RULINGS, tells him in one line, and asks only a product call no rule covers.

---

## 2026-09-16 — a fix round carries about five findings

> reflect · 2026-09-16 · memory:feedback_subagent_token_budget · 2026-10-27 · THV-1577 · THV-1580 · broken-rule · applied · seen 4

**What happened.** The THV-538 build agent reached 347k tokens. Andres: "that feels excessive for
one subagent ... make sure agents have tight [budgets]". A THV-578 fix-forward brief with 11 items
plus e2e ran to about 265k.
**Why.** One agent held the build, the suite output and the review fixes in one window, and its
judgment degraded as the window filled.
**What changed.** The 250k budget was already in `references/brief.md` STANDING. Step edit in the
fix-round brief: carry about five findings per round and split a larger set by concern into panes
whose files do not overlap. 2026-10-31: THV-918 still sent rounds of 10 and 11, so Handling findings now states the cap where main decides the round. Seen 3.
2026-11-05: THV-1577 and THV-1580 still carried 15 to 18 items, because "user-facing" let code-review findings past the cap. Handling findings now counts every finding in the round, whatever review produced it. Seen 4.

---

## 2026-09-06 — shard a large review

> reflect · 2026-09-06 · memory:feedback_shard_thermos_reviews · correction · applied · seen 1

**What happened.** Andres stopped a single U02 Thermos review agent after it used about 372k
tokens on a whole-branch diff (backend 6k added lines, frontend 29k).
**Why.** One reviewer reading the whole diff blows the window and re-reads findings it barely
needs.
**What changed.** Step edit in `references/review.md` verifier brief step 5: past about 1k added
lines, shard the review by surface from `git diff --numstat`, with one shared BRIEF.md, one small
findings file per shard, and sonnet for structural and lower-risk shards.

> reflect · 2026-10-24 · THV-1372 · skill-gap · applied · seen 1

**Parity ran on screens nobody designed.** THV-1372's "Where" list came from grepping "Homework", so
it named legacy parent popups, the old To Review list and the original wizard's welcome-back. The
builder shot parity of those, main showed the grid as evidence and merged #406. Andres: "We never
designed that." Only the wizard line was in scope.

**Why.** A parity grid of undesigned screens reads as design evidence when it is none.

**How to apply.** Parity pairs a built state with its board frame. No frame, no parity row; a copy
edit on such a screen gets one before/after line.

> reflect · 2026-10-26 · THV-1389, THV-1310, THV-477, THV-1374 · process · applied · seen 1

**Ceremony per PR cost two days.** THV-1389 shipped as 5 PRs, and homework (477) and material facts
(1374) waited behind a separate catch-up PR (#443) through 4 CI rounds. Each PR repeated the local
test loop, CI and review, so fixes surfaced one PR at a time. Andres: "We want PRs to be just a way
for us to organise the worktrees ... one parent ticket to one PR."

**Why.** One solo dev with agents on one machine: main dispatches, reviews and merges. A PR is a
container for one unit of work, not a reviewer's ceremony.

**How to apply.** Step 1: a parent or a dependent chain is one dispatch, one agent in both repos,
one branch and one PR per repo. Commit per ticket and append fix rounds to the open PR.
