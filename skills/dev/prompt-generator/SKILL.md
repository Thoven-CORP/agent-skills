---
name: prompt-generator
description: Writes each Workflow step's why and done lines and one runnable Check per exit criterion at ticket cut, after orchestrate, and improves a pasted agent prompt. Use at ticket cut, or to improve a prompt.
---

# Prompt generator

A ticket's Workflow has two parts that need the ticket's own words: why each skill runs and when it is done, and the Checks. orchestrate has already written Class, Blocks, Principles, Steps, Moments and Main steps. to-tickets calls this skill at cut, and dispatch-work copies the result into the brief.

1. Read the ticket's Exit criteria and its Workflow. When it has no Workflow, run `/orchestrate` first. Done when you can name each step's skill and each exit criterion.
2. Rewrite each step as "why …, done when …" after its skill, keeping the skill, the order and any plain-text step, Main steps included. A plain step gets its done line the same way. The why says what that skill settles for this ticket. The done line is one condition a reader sees in the report. Done when every step, skill or plain, ends on a done line that names something of this ticket.
3. Write the Checks, one per exit criterion, from its Measured line: the command or route, and the value it must return (with the old value when the criterion is a before and after). A check that stays green while the outcome is false is rewritten. For a number, `/benchmark-checklist` sets the claim, the baseline and a repeatable measure. Done when each exit criterion has one Check a builder runs once.
4. Add repo facts from [references/repo-facts.md](references/repo-facts.md) to the ticket's Build from, as links by path, never to the Workflow: the backend section for a Rails ticket (detect it by `Gemfile`, or an origin containing `backend-remote`), the frontend section for a Next.js one (`app/` router, or `frontend-remote`). A ticket across both repos reads both. Done when each pattern file and rule the ticket needs is named by path.
5. Write a blank line before and after each of Steps, Moments, Checks and Main steps, or Linear folds the label into the list above it. After the ticket is saved, read it back with the Linear MCP `get_issue`, put its description in a file, and run `~/thoven/agent-skills/scripts/check-skill-routes.sh --workflow` and `~/thoven/agent-skills/scripts/workflow-blocks.py check` on that file. Done when both exit 0 on the read-back.

The type templates in `references/frontend-templates/` and `references/backend-templates/` show the shape of a ticket's sections, each with its Workflow and Check.

## Improving a pasted prompt

A pasted prompt is not a ticket. Check it against the universal items (goal, scope, success criteria that a command returns, context enough to avoid a guess, and any routed skills from [orchestrate's skill index](../orchestrate/references/skill-index.md)), list the gaps (use `/decisions` when multiple open calls need a pick), and redraft once the user picks. Keep the original voice and add only what is missing. The framework catalogs are `references/frontend/prompting-frameworks.md` and `references/backend/prompting-frameworks.md`.
