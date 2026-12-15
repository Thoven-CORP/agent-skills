---
name: orchestrate
description: Names the skill an ambiguous request should run, from the one index of routed Thoven skills. At ticket cut, classifies the ticket and writes its Workflow section from workflow blocks, designing the workflow when the work is large. Use for an ambiguous request, "which skill", "figure it out", or cutting a ticket.
---

# Orchestrate

[references/skill-index.md](references/skill-index.md) is the one index of routed skills: per skill its job, what it is for, what it is not for, and the build moment it fires at. [references/workflow-blocks.md](references/workflow-blocks.md) holds the twelve workflow blocks. Other skills point here and keep no skill list of their own.

Two jobs: route an ambiguous request, and build a ticket's workflow at cut.

## First job: route a request

1. Detect the repo, since each repo has its own schema: backend when `Gemfile` exists in cwd or a parent, or `git remote get-url origin` contains `backend-remote`; frontend when `package.json` sits beside an App Router `app/`, or origin contains `frontend-remote`. When neither matches, ask once.
2. Classify. Done when a JSON record is in context.

   Frontend:

   ```bash
   classify ~/thoven/agent-skills/evals/schemas/orchestrate-frontend.json
   ```

   Backend:

   ```bash
   classify ~/thoven/agent-skills/evals/schemas/orchestrate-backend.json
   ```

   stdin is the user request.
3. If `status` is `answered` and `answers.destination.binding` is true, invoke that skill. Done when the named skill is running.
4. If `status` is `undecided` or binding is false, read the index and name one destination from it that fits the detected repo. Take the row whose Use for matches, and let its Not for send you to the sibling.
5. If no row or block fits, or the work is a large migration, an ambitious multi-part change, or work Andres reviews after stepping away, design the workflow with [references/design-a-workflow.md](references/design-a-workflow.md). Done when its phase list is written down.

## Second job: the ticket's workflow

to-tickets and workspace triage acceptance call this at ticket cut. dispatch-work reads the result and never rebuilds it.

1. Classify the ticket: run `classify` on the repo's schema (step 2 of the first job) with the ticket's text as stdin. Each binding answer fills its question; the moves, frame, state and risk answers add the surface motion and the signals. Answer what is left unbound yourself from the five questions in workflow-blocks.md. Done when the Class line holds an answer to each question.
2. Run `~/thoven/agent-skills/scripts/workflow-blocks.py match "<Class line>"`. Done when the Blocks line names each block it prints.
3. Compose the steps (workflow-blocks.md, "Composing steps"): builder blocks merge into Steps, one step per skill at its Fires at moment, and blocks that run in main go under Main steps. Add each modifier's step and the moments from the index's Fires at column. When no builder block holds, compose Steps from the index. When size is large, split the work with [references/design-a-workflow.md](references/design-a-workflow.md) and give each unit its own Workflow. Done when every step ends on a done line.
4. Write the ticket's Workflow section: Class, Blocks, Principles (two or three, each an installed principle skill, written without the slash), Steps, Moments, Checks and Main steps, in that order. prompt-generator then writes each why and done line and the Checks. Done when `scripts/check-skill-routes.sh --workflow` and `scripts/workflow-blocks.py check` both pass on the section.

## Rules

- Name one destination. A second choice is a question, not a recommendation.
- Give one sentence of reason.
- A named skill routes to itself. Run what the human typed.
- Mid-workflow, continue the current skill.
- A structure question ("who calls X", "what breaks if I change Y", "how does A reach B") goes to the detected repo's graph before any skill is named, per the root `CLAUDE.md` "Shared tools". The index's `/blast-radius`, `/how` and `/why` rows take it from there.

## Keeping the index honest

After editing the index, a block or a schema in `evals/schemas/orchestrate-*.json`, run the three gates below. Done when all three pass. The schemas are the classifier's outcome lists, and `scripts/check-skill-routes.sh` fails when a schema key has no index row or an index row is in no schema, so the index and the classifier cannot drift apart.

```
scripts/check-skill-routes.sh skills/dev/orchestrate/SKILL.md skills/dev/orchestrate/references/*.md evals/schemas/orchestrate-frontend.json evals/schemas/orchestrate-backend.json
scripts/check-skill-routes.sh --workflow skills/dev/orchestrate/references/workflow-blocks.md
scripts/workflow-blocks.py check --schema evals/schemas/orchestrate-frontend.json --schema evals/schemas/orchestrate-backend.json
```
