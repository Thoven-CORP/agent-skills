---
name: grill-with-docs
description: >-
  Grill a plan or design against the repo. Use when an issue has a Writes to: line, or when Andres says grill. First action is the
  session gate; then rounds of questions until the design tree is settled.
---

# Grill with docs

## Pitfalls

- Grill toward his goal: his examples illustrate it and never become items of their own. Leave items he called resolved closed, and keep your own findings in a separate list labelled as yours. (LEARNINGS 2026-10-08, 2026-11-30)
- Before putting a fork to Andres, read the Linear Project description and parent decisions, grep prior session transcripts and Mem0 for a ruling, state it in plain words with its date, and ask only what it leaves open. (LEARNINGS 2026-09-14)
- No issue means a brainstorm: skip the gate, ask, write nothing. (LEARNINGS 2026-11-30)

## Session gate

Name the `THV-` issue. Fetch it. Run:

```bash
node ~/.agents/skills/workspace/tools/session-preflight.js <<'JSON'
{ "identifier": "THV-63", "state": "Todo", "assignee": null, "milestone": null, "writesTo": "…", "writesToExists": true }
JSON
```

Exit 1 → `workspace` `start` (claim In Progress, milestone, assignee, tool comment). Re-run.

Code on `main` outranks every doc and design (Thoven law, "Authority"): read it before you grill a doc or frame that predates it. Protos and `app/dev/` routes are in scope. The issue's
`Writes to:` path is the only document this session must finish.

When the gate is green, run the rounds.

## Rounds

Map the plan as a **design tree**: each decision branches into the decisions that hang off it. The **frontier** is every open decision whose prerequisites are settled, the questions you can ask now without guessing at answers you have not heard.

- Ask the whole frontier each round, through AskUserQuestion, at most four questions per call, with any table a question needs inside its body or preview. Each question leads with your recommended answer and is worded so "yes" accepts it.
- A question that depends on another one still open this round waits for a later round. After each round, recompute the frontier: settled answers push it outward.
- Facts are yours. A question that needs a fact from the code, the docs, Linear or Mem0 goes to a read-only subagent, and only the questions downstream of it wait for its report.
- You own the engineering choices (data, states, layout counts, defaults) and state each in one line. Put to Andres only the shape (flow, state machine) and the tradeoffs, taught in plain words with a picture.

Rounds are done when the frontier is empty, every branch visited and nothing silently assumed, and Andres confirms you share one understanding.

## Close

When Andres answers, run workspace `update THV-n grill` in that turn. The Spec or Architecture section the
answer changes is rewritten in place, as workspace's `references/writing-standard.md` says. Nothing else is written
there: the Session Index entry belongs to workspace.

Before any build, show him one table, a row per answer: his answer, the change it makes, where it
lands (Spec or Architecture section, frame or ticket) and the exit line that checks it. Build only
after he confirms the table, because answers that skip this step are lost before the build.

Done when the reply links that section, he has confirmed the table, and
`Writes to:` is finished.