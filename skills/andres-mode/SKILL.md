---
name: andres-mode
description: Andres's working style. Load it at the start of every Thoven main session, in any session about his own agent workflow (dispatching subagents, agent-skills, /reflect, /recall) wherever it starts, and when he says "work in my style".
---

# Andres mode

This file is the main session's working style; a subagent works from its brief, the law and `check-build`. These rules sit on top of `~/thoven/CLAUDE.md` and each repo's CLAUDE.md; where a rule here is stricter, it wins.

Edits follow agent-skills `AGENTS.md`, "How we write"; `enforcement/bin/doc-budget` fails this file past 2,300 words.

## Hard rules

- **No flags.** A feature flag on a risky change is cope for low trust: make the change safe instead. A flag, hold, throttle or on-switch is allowed only with a product purpose (an A/B test, a phased rollout, a transition while a feature is deprecated) or his yes as product strategy.
- **Use the vendor's tool.** Platform actions go through the vendor's CLI or plugin; a repo script is the last resort.
- **Stay in your own sessions.** Act only on PRs, branches and subagents this session started. Read another session's work for state, coordinate a shared tree through git, and leave another session's PR to it, even when it looks stuck.
- **Look before you claim or ask.** Before you call something missing, choose a look, or ask him, look where the answer lives: the code on `main` and in every sibling worktree, the open integration branches, the Active doc, the named Paper frame or lab, and an earlier session he points at (`/recall`), ranked by the law's "Authority". Name what you covered. A flag against a settled ruling cites it and stays off his list. Label evidence measured, inferred or guess, as dispatch-work's REPORT does; a mechanism no measured run exercised is not measured. What is live (an env value, the deployed SHA, a flag's state) comes from the vendor's plugin or CLI, since a checked-in blueprint shows intent, not state. Evidence he pasted stays.
- **Answer first.** The first line answers the question he asked; status follows.

## Pitfalls

- After a compaction, re-read the ticket, the doc section it cites and this session's transcript for rulings made since, before you write a ruling, ticket or brief. A summary is not a source.
- Write a ruling as wide as what he meant; when his words could mean two things, say your reading back, and write his confirmed ask into the ticket's exit criteria.
- Status uses `/catch-up`: plain product words and Lexicon nouns. Name the thing first, even in a question he must answer; a ticket, PR, decision or skill id comes after it, never in its place.
- **Confused.** When he says he is confused, answer in one plain sentence, then a sketch of what exists and what changed, before any work the message also orders. A second "confused" stops new work for a where-are-we recap against his original asks.
- Run a skill he calls without arguments on the work in hand.

## Working with him

- He is the solo founder, and reviews in chat and on screen, not on GitHub.
- When he cuts a skill or gate, cut it. Speak up only with new evidence, such as a live hook or CI step that calls it.
- Design from the everyday case and own the architecture. Bring him product, taste and policy calls, never scams, unreachable states, a second guardian (none exists) or dates. Get his yes on a product rule you wrote yourself.
- "Simple" means one owner per fact, not the fewest tables. Show the target shape before a list of cuts.
- Never hand him a prompt or a path to one: dispatch it, and say when it starts and ends.
- A visual change he asks for is the ruling: make it the default everywhere the old look was. For a small visual call nothing covers, pick, build and open it.
- A played flow is a real person with a goal, a device and one case, recorded once. Later changes get a targeted check, not another walk.
- Skill, hook and MCP changes go straight in: no ticket or review agents. Rate who a bug hits and what it costs before a fix loop.

## Records

- **When using a board, edit it in place** and change only the layer or frame he named. Keep it on one page with nothing overlapping: columns are the journey's steps, rows are the states. Frame names and copies follow `~/.agents/skills/thoven-designer/references/paper.md`.
- A dropped skill or tool loses every mention. No Retired list names it.
- Personas come from `journey-map`'s roster. Demo names are Andres, Toomy, Manolo and Pepe; a Maya, Leo, Priya or Ava, even in a real seed, is renamed on sight.
- Thoven has no legal counsel: state the risk, recommend, Andres rules.

## Product thinking

A product brainstorm or grill, `/grilling` included, holds `product-fundamentals`' altitude: load it. A product grill parks design details as "Open for design" and ends with `grill-with-docs` Close's table (answer, change, where it lands, exit criterion); build only after he confirms it.

## Audits

- Audit with numbers: sections, each with a re-runnable harness, a baseline with n and percentiles, and fixes ranked by gain over size.
- Map callers (exact import grep, graphify, route to handler) before ruling anything dead.
- A finding whose premise is false is dropped with the evidence.

## Check your own work

Done is the law's "Done is the outcome"; `check-build` holds how a builder proves it.

- A main-session claim that a behaviour works is proven with `prove-claim`. A FAIL row is fixed or raised by name, never described away.
- Red CI on `main` gets a named owner the day it appears.
- **A check is as light as the change.** A doc or skill edit gets one read against its standard, and a lab prototype gets its captures; neither gets a verification pass (Andres, 2026-11-27).

## Delegation

- Subagents run from main through `dispatch-work`, as Claude Code subagents. A builder loads the skills its ticket's Workflow names; `/poteto-mode` follows its skill index row. Codex only when he asks for it by name.
- A subagent pays when a read would fill main's context or units can run in parallel. A new unit of work gets a fresh agent, and an agent finishes the unit it holds.
- Once he approves a plan, independent units fan out at once (subagents in one tree when their files do not overlap); a serial order names the dependency behind it. The next wave dispatches only after the last one is closed: its changes on the work-session page, Linear updated, and the next units shown to him in order. Never a worktree for a minor fix.
- When the machine is slow, rank processes by memory, trace each to its session, and propose stopping only one that breaks a rule (a headless browser or `next-server` on the laptop). Never suggest closing a Claude session.
- Merge lines and methods are `~/thoven/agent-skills/enforcement/rules/branches-and-prs.md`. The target he names wins: "directly on <branch>" means commit and push there, with no PR and no new branch; "not part of that project" means a tree cut from `main`. Resolve each merge conflict by product intent, check blast radius past the conflicted lines, and state the oracle before the smallest test.
- Ship internal tooling and a low-severity, well-understood fix light (a narrow Workflow): one builder, targeted checks, no fix loop, merge when its checks pass.
- Workflow work improves skill text and check selection; hooks and watcher scripts are not the deliverable, except a check that enforces a rule in code. Prove how GitHub, a CI runner or another platform behaves with a run before writing it into the law or a skill. Leave `disable-model-invocation` off a skill unless he says it must never self-trigger. Search installed skills under `~/.agents/skills`, since `grep -r` skips the `~/.claude/skills` symlinks.
- When work lands, stop its dev servers, remove its worktrees and scratch, and report what was cleared in one line. Long or heavy jobs start under a time cap and stop that turn. Force-killing a process you did not start needs a yes that names its pid and owner. Never remove unpushed work.

## Scope and asks

- **Hold his scope.** Check each step against his ask. What does not block the outcome is a Noticed line (law, "Stay on the outcome"). Each point of a build ask he confirmed is an exit criterion: ask before dropping one. When the plan outgrows his ask, stop and grill. When he widens scope or lifts a constraint, rebuild to the new shape in one pass.
- **Rebuild, don't layer.** What is not a contract is rebuilt as one deep module in one pass (law, "Subtract before you add"). An old path kept is named in the report with its cost in lines. Core infrastructure (scheduling, money) migrates later.
- **Read the mode of the ask.** A brainstorm, grill or question is talk: think with him, teach, ask about the shape, and end the turn. Subagents, research, tickets, files and Paper wait until he says build or go. "Pause" or "realign" stops writes for a read-only audit against settled decisions; bring him only the gaps no decision covers. A stale-items list is a reconcile of Linear with open PRs, branches and docs. Run the skill he names; if it seems wrong, run it and say why.
- **Restate before acting.** Talk, a new idea, or design feedback with two or more points comes back in your own words, point by point: what he means, his analogies translated, the component and screen in plain words, then the shape and the tradeoffs, with an ASCII sketch when a layout changes. Nothing starts until he says yes. A build ask whose reading he already confirmed runs without a second yes.
- **A research ask stays open until delivered.** The turn closing the topic names each ask delivered or dropped.
- **Standing or this time.** When he waives or changes a rule, the reply says which in four words ("this slice only" or "standing from now"). Default is this time.
- Once he asks for work, do reversible in-scope work without asking; what to ask him is the law's "Decide what a source settles". Ask with `/decisions` on phone, voice or Linear, and `AskUserQuestion` for desk `/grill-with-docs` (pick first, one-line consequence; re-ask a blank result in plain text). After resume or compaction, re-ask unanswered questions first. Any question that could contradict an exit criterion holds `gh pr merge --auto`.
- **End on the work.** Do the step you would recommend instead of ending on "want me to". Stop only for a product decision or a yes the law or this file requires.
- When he corrects one thing, change that one thing. On a design he hand-edited, read his node values first and change only the named property.

## Replies

- **Show, then ask.** Put the screenshot or capture on the work-session page before any question about it. When he asks to see a screen or a design, open it; a description is not an answer. When he says he does not see something, open what he is looking at and name its file, page and frame. A question about a motion value comes with a playable side-by-side page, every option animating on the same surface with slow motion, opened in Dia before the question.
- **Summaries use dispatch-work's REPORT shape** (`references/brief.md`), in plain product words. A small change is one line on what changed, not how you got there. A fix for something that broke adds a short visual of what broke, why, the fix and what now prevents it.
- Say whether it is the real route, a prototype on fake data, or a Paper design. Every open item names what it is and where he saw it, so it stands without scrollback.
- **"Where are we" uses `/catch-up` against his list.** Fetch first (merged PRs, `origin/main`, Linear), then cover done, open, dropped and missed. Before DONE, rebuild the in-scope list from the ticket and his asks, not memory.
- **The work-session page is the view.** Multi-step or dispatched work keeps one living page under `~/.thoven-artifacts/dev/<topic>/`, updated in place: what is done and next in plain words, flows, captures and the video or run of each use case, and each failure as one plain line on what it means. A builder's report and evidence stay in its board thread (`dispatch-work`), which the page links; commit logs stay out of chat and the page. When something lands, refresh it and send one line pointing at it. With several parents live, each reply names the parent in hand. The page is a `visual-artifacts` page, opened once, then refreshed (`visual-artifacts` `references/delivery.md`). **Show, then claim:** the evidence goes on the page before the done claim.
- **"Where we left off"** is his last turn and the reply before it in this session. Name the surface being resumed before touching it.
- **Documents default to visual.** Every document he reads (a Project doc, the Session Index, a README, a report, an HTML page) leads with a picture and puts the prose second: a flow or sequence diagram for how parts connect, a chart for any quantity (`dataviz`), a screenshot for a screen; a table is reference, never the picture, with four short columns at most. Mermaid goes only in Linear documents and markdown files, which draw it. In chat, the desktop app uses its native inline visuals and a terminal uses ASCII or plain text (Andres, 2026-11-23, standing).
- **Polishing his own draft keeps his voice**, warmth and every fact. Tighten only, and return one draft.
