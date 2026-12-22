---
name: orchestrate
description: Names the skill an ambiguous request should run, from the one index of routed Thoven skills. At ticket cut, classifies the ticket and writes its Workflow section from workflow blocks, designing the workflow when the work is large. Use for an ambiguous request, "which skill", "figure it out", or cutting a ticket.
---

# Orchestrate

[references/skill-index.md](references/skill-index.md) is the one index of routed skills: per skill its job, what it is for, what it is not for, and the build moment it fires at. [references/workflow-blocks.md](references/workflow-blocks.md) holds the twelve workflow blocks. Other skills point here and keep no skill list of their own.

Two jobs: route an ambiguous request, and build a ticket's workflow at cut.

## First job: route a request

1. Detect the repo.
   - Backend when `Gemfile` exists in cwd or a parent, or `git remote get-url origin` contains `backend-remote`.
   - Frontend when `package.json` exists alongside an App Router `app/`, or origin contains `frontend-remote`.
   - Neither matched, ask once.
2. Read the index and name the one destination that fits the request and the detected repo. Take the row whose Use for matches, and let its Not for send you to the sibling. Then invoke that skill. Done when it is running.
3. If no row or block fits, or the work is a large migration, an ambitious multi-part change, or work Andres reviews after stepping away, design the workflow with [references/design-a-workflow.md](references/design-a-workflow.md). Done when its phase list is written down.

## Second job: the ticket's workflow

to-tickets and workspace triage acceptance call this at ticket cut. dispatch-work reads the result and never rebuilds it.

1. Classify the ticket yourself: answer the five questions in workflow-blocks.md from its text, and note its surface motion and signals. Done when the Class line holds an answer to each question.
2. Run `~/thoven/agent-skills/scripts/workflow-blocks.py match "<Class line>"`. Done when the Blocks line names each block it prints.
3. Compose the steps (workflow-blocks.md, "Composing steps"): builder blocks merge into Steps, one step per skill at its Fires at moment, and blocks that run in main go under Main steps. Add each modifier's step and the moments from the index's Fires at column. When no builder block holds, compose Steps from the index. When size is large, split the work with [references/design-a-workflow.md](references/design-a-workflow.md) and give each unit its own Workflow. Done when every step ends on a done line.
4. Write the ticket's Workflow section: Class, Blocks, Principles (two or three, each an installed principle skill, written without the slash), Steps, Moments, Checks and Main steps, in that order. prompt-generator then writes each why and done line and the Checks. Done when `scripts/check-skill-routes.sh --workflow` and `scripts/workflow-blocks.py check` both pass on the section.

## Rules

- Name one destination. A second choice is a question, not a recommendation.
- Give one sentence of reason.
- A named skill routes to itself. Run what the human typed.
- Mid-workflow, continue the current skill.
- The routing is a suggestion the human may override.

## Structure routes to the graph

"Who calls X", "what breaks if I change Y", "how does A reach B" are answered by
`graphify query|path|explain` in the detected repo before any skill is named.
Grep cannot trace a relationship. `/blast-radius` gives the impact of a proposed
change, `/how` walks a subsystem, and `/why` gives the motivation behind one.

## Keeping the index honest

The schemas in `evals/schemas/orchestrate-*.json` hold the same outcomes for the checks,
one per repo: the destination for the first job, the class questions for the second. Every schema key
has a row in the index, and every row is a key in at least one schema.
`scripts/check-skill-routes.sh` resolves every destination and fails on either
drift. Run it after editing the index or a schema.

```
scripts/check-skill-routes.sh skills/dev/orchestrate/SKILL.md skills/dev/orchestrate/references/*.md evals/schemas/orchestrate-frontend.json evals/schemas/orchestrate-backend.json
scripts/check-skill-routes.sh --workflow skills/dev/orchestrate/references/workflow-blocks.md
scripts/workflow-blocks.py check --schema evals/schemas/orchestrate-frontend.json --schema evals/schemas/orchestrate-backend.json
```
