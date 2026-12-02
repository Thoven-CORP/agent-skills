---
name: orchestrate
description: Names the skill a request should run, from the one index of routed Thoven skills, and designs the workflow when no skill fits (a large migration, an ambitious multi-part change, work Andres reviews after stepping away). Use for an ambiguous request, "which skill", or "figure it out".
---

# Orchestrate

[references/skill-index.md](references/skill-index.md) is the one index of routed skills: per skill its job, what it is for, what it is not for, and the build moment it fires at. dispatch-work and prompt-generator read it there and keep no skill list of their own.

1. Detect the repo.
   - Backend when `Gemfile` exists in cwd or a parent, or `git remote get-url origin` contains `backend-remote`.
   - Frontend when `package.json` exists alongside an App Router `app/`, or origin contains `frontend-remote`.
   - Neither matched, ask once.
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
5. If no row or chain fits, or the work is a large migration, an ambitious multi-part change, or work Andres reviews after stepping away, design the workflow with [references/design-a-workflow.md](references/design-a-workflow.md). Done when its phase list is written down.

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

The schemas in `evals/schemas/orchestrate-*.json` are the classifier's outcome
lists, one per repo; the index is the fallback and the reference. Every schema key
has a row in the index, and every row is a key in at least one schema.
`scripts/check-skill-routes.sh` resolves every destination and fails on either
drift. Run it after editing the index or a schema.

```
scripts/check-skill-routes.sh skills/dev/orchestrate/SKILL.md skills/dev/orchestrate/references/*.md evals/schemas/orchestrate-frontend.json evals/schemas/orchestrate-backend.json
```
