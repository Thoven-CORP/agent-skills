---
name: dispatch-work
description: >-
  Hand a Linear ticket to a Claude Code builder subagent from main and bring it back reviewed. Use
  when handing a ticket, slice, follow-up or fix unit to a builder, writing its brief, answering its
  plan, question or problem report, or reviewing, merging and closing its work.
---

# Dispatch work

Main hands one Linear ticket, or one parent with its chain, to a fresh Claude Code subagent (the
Agent tool), keeps working while it builds, reads its board thread, runs the one review and closes
the ticket. The thread is the build's one log: no brief, state, report or evidence file. Main owns Linear, pushes and Andres's calls; the builder owns the code on its branch.

## Pitfalls

- Make a small visual correction from Andres yourself, exactly as worded, and measure its computed style before you report. Dispatch multi-file builds only.
- Builders in parallel in one tree each own named files; name one owner for each shared file (`globals.css`, `components/ui/*`, the colour tokens).
- Right before `gh pr merge`, list the ticket's Linear comments: a ruling newer than the last commit holds the merge until the diff applies it.
- Findings, from Andres or a review, go through [review.md](references/review.md) "Handling findings" before any fix dispatches; each fix goes out through [brief.md](references/brief.md) "Fix round", one cause per builder.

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

## 2. Brief

1. Read the ticket, the Active docs it links, and the Project's latest Update. Check each against the code on `main` (law, "Authority"). A ruling the docs lack goes in with `workspace` `update THV-n grill`. A ticket that lays out a screen nobody has settled runs `compose-screen` first, and its grey page goes in the brief.
2. Fill [references/brief.md](references/brief.md) and post it as the root of the build's thread.

**Done when:** the brief has no `<<…>>` slot left. A slot you cannot fill means the ticket is not ready.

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

Read the thread with `vb read "<thread id>"`. The builder's first reply is its PLAN (`kind=plan`,
brief.md): read it when it arrives and reply under it with any correction, above all a role or
journey it left out. A `kind=question` reply gets an answer in the thread and its id by SendMessage.
To stop a builder, or hand its tree to another session, use `TaskStop`: a message waits until its next tool
round. A `kind=problem` reply names a broken file, credential, permission or tool: fix it or route the
builder around it, and fix this skill's tooling when the fault is there. The REPORT is the last
reply, `kind=report`, and the builder's final message names it.

| Status | Main does |
|---|---|
| `DONE`, every journey proved | Step 5 |
| `DONE` with a journey unproved | Send it back once, naming each; on a second miss, prove it yourself in step 5 |
| `DONE_WITH_CONCERNS` | As `DONE`; the concerns join the review's findings |
| `NEEDS_CONTEXT` | Answer from Linear and this session; a call only Andres can settle (law, "Decide what a source settles") goes to him via `/decisions`, and his answer is written with `workspace` (Ruling), which Build from links |
| `BLOCKED` | Context gap: answer it. Too hard: a fresh builder one model tier up. Too big: split the ticket |

A correction is an edit to the ticket in Linear, then one message to a running builder:
`THV-x updated: <section>. Re-read the ticket.`

**Done when:** every builder has reported and each report is handled.

## 5. Review

Push, open the PR with its body written as `branches-and-prs.md` "PR body" says (`workspace` `update THV-x pr <n>`), then follow
[references/review.md](references/review.md). Watch CI and the merge queue with `/babysit-pr`.

**Done when:** every journey in the PLAN has its proof at the head SHA, and every finding is handled
as review.md says.

## 6. Close

1. Arm auto-merge once the review passes; after the merge, run `/babysit-pr` "After the merge".
   Comment where the work lives: "Merged on `<branch>`, reaches `main` when the branch lands", or
   "Done on `main`, on staging".
2. Every sub-issue opened for a finding is Done before this ticket closes.
3. Run `~/thoven/agent-skills/enforcement/bin/thoven-gc --auto --ticket THV-<id>`. It removes the ticket's trees on both machines when their work has landed and says why when it keeps one.

**Done when:** the ticket reads Merged or Done with that comment, and `git worktree list` no longer
shows its own tree.
