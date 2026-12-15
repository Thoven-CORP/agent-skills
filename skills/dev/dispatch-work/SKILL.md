---
name: dispatch-work
description: >-
  Hand a Linear ticket to a Claude Code builder subagent from main and bring it back reviewed. Use
  when handing a ticket, slice, follow-up or fix unit to a builder, writing its brief, answering its
  question or problem report, or reviewing, merging and closing its work.
---

# Dispatch work

Main hands one Linear ticket, or one parent with its chain, to a fresh Claude Code subagent (the
Agent tool), keeps working while it builds, reads its board thread, runs the one review and closes
the ticket. The thread is the build's one log (THV-2217): no brief, state, report or evidence file. Main owns Linear, pushes and product calls; the builder owns the code on its branch.

## Pitfalls

- Make a small visual correction from Andres yourself, exactly as worded, and measure its computed style before you report. Dispatch multi-file builds only. (LEARNINGS 2026-10-01)
- Compare the ticket's flow wording with the frames it names before you dispatch, under the law's "Authority". Fix the ticket in Linear first. (LEARNINGS 2026-10-09)
- Write each ruling Andres gave in chat with `workspace` (Ruling) before dispatch; the ticket's Build from links the edited heading. (LEARNINGS 2026-09-27)
- Builders in parallel in one tree each own named files; name one owner for each shared file (`globals.css`, `components/ui/*`, the colour tokens). (LEARNINGS 2026-11-23)
- Right before `gh pr merge`, list the ticket's Linear comments: a ruling newer than the last commit holds the merge until the diff applies it. (LEARNINGS 2026-10-03, 2026-10-22)
- Put a batch of findings Andres reports through [review.md](references/review.md) "Handling findings", grouped by cause, before any fix dispatches. A cause that is a module's shape gets an architecture pass over that flow first. (LEARNINGS 2026-11-30)
- Send every follow-up and fix unit through [brief.md](references/brief.md), one fix per builder, opening with its STANDING line and pointed at the ticket's exit criteria and the blocks they touch. (LEARNINGS 2026-11-30, 2026-12-03)

## 1. Ready, then pick the model

A ticket is ready when every `Blocked by` issue has merged into `main` (Linear plus
`git log origin/main`), no session holds it (its status), and it carries a Workflow that passes the
route gate: copy the Workflow section to a scratchpad file and run
`~/thoven/agent-skills/scripts/check-skill-routes.sh --workflow <file>`. A blocked ticket goes back to
Andres with the blocker named. A ticket with no Workflow, or one the gate refuses, goes back to
`/to-tickets`, where `orchestrate` and `prompt-generator` write it.

Pick the subagent's `model` and `effort` from `~/.claude/pstack-models.md`, "Difficulty tiers".

**Done when:** the blockers are merged, nobody holds the ticket, the gate exits 0 on its Workflow, and
you can name the model, the effort and why.

## 2. Ticket, then brief

The brief is the ticket plus its Workflow, copied verbatim but for its Main steps, which main runs after the REPORT. The ticket holds Outcome, What to build,
Build from, Exit criteria, Workflow and Leave alone, as the workspace Build ticket template lays them out. Its exit criteria are the eval
([WORKFLOW.md](../workspace/references/WORKFLOW.md), "Exit criteria"): what done is and how it is
measured, never a list of steps.

1. Read the ticket, the Active docs it links, and the Project's latest Update. Check each against the code on `main` (law, "Authority"). A ruling the docs lack goes in with `workspace` `update THV-n grill`.
2. Fill [references/brief.md](references/brief.md) from the ticket and its Workflow, and post it as the
   root of the build's thread.

**Done when:** every ticket section is filled, each exit criterion says how it is measured, the
brief holds the Workflow word for word but for its Main steps, with one Check per exit criterion, and it has no `<<…>>`
slot left. A section you cannot fill means the ticket is not ready.

## 3. Launch

1. Make the tree: `~/thoven/agent-skills/enforcement/bin/thoven-worktree create <fe|be> <area> <n> --project <P> --kind <K>`.
   Exit 4 prints the Project's existing tree as the last line: work there. Record the base SHA.
2. Launch one Agent call: `subagent_type: "general-purpose"`, the model and effort from step 1,
   brief.md's "Launch prompt" with the thread's id as its prompt. A ticket across both repos is one builder whose brief names
   both trees.
3. `workspace` `update THV-x started`.

**Done when:** the brief is the thread's root, the Agent call is running and the ticket reads In
Progress.

## 4. Answer

The builder's REPORT is the last reply in its thread, labelled `kind=report`; its final message
names that reply. Read it with `vb read "<thread id>"`. A question arrives as a `kind=question`
reply: answer it in the thread, then tell the builder the answer's id. A `kind=problem` reply names a
broken file, credential, permission or tool: fix it or route the builder around it, and fix or file
a fault in this skill's own tooling (law, "Own what you find").

| Status | Main does |
|---|---|
| `DONE`, each exit criterion measured | Step 5 |
| `DONE` with a criterion unmeasured | Send it back once, naming each unmeasured criterion; on a second miss, measure it yourself in step 5 |
| `DONE_WITH_CONCERNS` | As `DONE`; the concerns join the review's findings |
| `NEEDS_CONTEXT` | Answer from Linear and this session; a product call goes to Andres via `/decisions` in plain words, and his answer is written with `workspace` (Ruling), which Build from links |
| `BLOCKED` | Context gap: answer it. Too hard: a fresh builder one model tier up. Too big: split the ticket |

A correction is an edit to the ticket line in Linear, then one message to a running builder:
`THV-x updated: <section>. Re-read the ticket.`

**Done when:** every builder has reported and each report is handled.

## 5. Review

Push, open the PR with its body written as `branches-and-prs.md` "PR body" says (`workspace` `update THV-x pr <n>`), then follow
[references/review.md](references/review.md): main's checks, one `review-change`, one fix round.
Watch CI and the merge queue with `/babysit-pr`.

**Done when:** every exit criterion has a verdict with its measurement at the head SHA, and every
finding is handled as review.md says.

## 6. Close

1. Arm auto-merge once the review passes; after the merge, run `/babysit-pr` "After the merge".
   Comment where the work lives: "Merged on `<branch>`, reaches `main` when the branch lands", or
   "Done on `main`, on staging".
2. Every sub-issue opened for a finding is Done before this ticket closes.

**Done when:** the ticket reads Merged or Done with that comment, and `git worktree list` no longer
shows its own tree.
