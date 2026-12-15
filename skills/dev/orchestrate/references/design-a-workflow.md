# Design a workflow

orchestrate sends work here when no row in the [skill index](skill-index.md) and no block in [workflow-blocks.md](workflow-blocks.md) fits, or the work is large (its SKILL.md, first job step 5). The deliverable before any code is the slice list: the parent's outcome cut into sub-issues that each build one journey deep, end to end.

Each principle named below is its `principle-<name>` skill; load one when its call comes up.

## 1. Frame

Write down, before the run starts:

- The outcome and every role and journey it reaches (parent, adult learner, student, teacher), from the code and journey-map's roster. Done is the outcome working for each of them (the law).
- The budget: the hours until Andres is back, and whether to finish fast or use them.
- The rigor: a one-way door or a high blast radius gets more gates and artifacts; a reversible step gets fewer.

Done when the outcome, the roles, the budget and the rigor are written down.

## 2. Split into slices

Big work splits into Linear sub-issues of the parent, written by `/to-tickets`:

- **Build slices.** Each is one journey for one role, vertical through both repos (workspace's `references/WORKFLOW.md`, "The words"), with its own Outcome, who it reaches, example criteria and Workflow. Riskiest unknown first; scaffold before features (principle-foundational-thinking).
- **Parallel slices.** Slices with no blocking edge between them run at once, each builder on its own worktree (principle-separate-before-serializing-shared-state). Blocking is a native relation.
- **One QA issue,** blocked by every build slice: `/qa-product` walks every role and journey the parent reaches.

Quality passes are not slices; each report offers them as a menu (workflow-blocks.md, "Quality passes").

An unproven tool, API or platform limit goes to `/first-principles` before any workaround. A one-way-door design goes to `/architect`, which runs `/arena`; a settled design gets no second arena. Audits and exploration that split across seams go to `/swarm`.

Show Andres the slices and the roles they reach; the journeys are his call. Done when the slice list is written down: it is the phase list orchestrate waits on.

## 3. Run and trail

Each slice is dispatched with `/dispatch-work` and proven on the real artifact against its outcome, never a self-report. Each verdict is VERIFIED, NOT VERIFIED or INCONCLUSIVE; INCONCLUSIVE is not a pass. A failed slice goes back to its builder with the specific failure for one fix round.

The trail is the build's board thread ([standing rules](../../dispatch-work/references/standing.md), "The thread"): one reply as each slice lands, with its verdict. A problem with the task or the environment (a missing file, a failing credential, a tool that fails without an error) is its own reply when found, so Andres sees it on return.

## 4. Hand back

The QA issue's walk is the whole check against the outcome. Encode a correction that recurred as a gate, a lint or a script (principle-encode-lessons-in-structure). Hand back with `/catch-up`, `/pr-brief` before any PR merge or review ask, and `/decisions` for open calls one per message.
