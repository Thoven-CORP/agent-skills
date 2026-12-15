---
name: prompt-generator
description: Writes a ticket's own words at cut, after orchestrate (each Workflow step's why and done lines, one runnable Check per exit criterion, and the sub-issue split of big work), and writes or improves a prompt for another session or agent. Use at ticket cut, or to write or improve a prompt.
---

# Prompt generator

## At ticket cut

orchestrate has written the Workflow's Class, Blocks, Principles, Steps, Moments and Main steps; what is left needs the ticket's own words. to-tickets calls this skill at cut, and dispatch-work copies the result into the brief.

1. Read the ticket's Outcome, who it reaches, its Exit criteria and its Workflow. When it has no Workflow, run `/orchestrate` first. A role the Outcome reaches with no example criterion gets one (journey-map's roster), and a ticket for anything a user sees gets its Usage line ([WORKFLOW.md](../workspace/references/WORKFLOW.md), "The ticket"). Done when you can name each role, each step's skill and each exit criterion.
2. When the Class line's size is large, split the work into sub-issues of one parent as [design-a-workflow.md](../orchestrate/references/design-a-workflow.md), "Split into slices", says: build slices, parallel slices and one QA issue, each with its own Outcome, criteria and Workflow. Run the steps below on each. Done when each sub-issue builds one journey deep.
3. Rewrite each step as "why …, done when …" after its skill, keeping the skill, the order and any plain-text step, Main steps included. The why says what that skill settles for this ticket. The done line is one condition a reader sees in the report. A quality pass the blocks do not hold stays off the list ([workflow-blocks.md](../orchestrate/references/workflow-blocks.md), "Quality passes"). Done when every step, skill or plain, ends on a done line that names something of this ticket.
4. Write the Checks, one per exit criterion, from its Measured line: the proof `check-build` picks for the change and the value it must return, with the old value for a before and after. Lint, type-check and a full suite are gates, never a Check. A check that stays green while the outcome is false is rewritten. For a number, `/benchmark-checklist` sets the claim, the baseline and a repeatable measure. Done when each exit criterion has one Check a builder runs once.
5. Add repo facts from [references/repo-facts.md](references/repo-facts.md) to the ticket's Build from, as links by path, never to the Workflow: the backend section when the Class line's surface names backend, the frontend section for any other surface, and both for both repos. Done when each pattern file and rule the ticket needs is named by path.
6. After the ticket is saved, read it back with the Linear MCP `get_issue`, put its description in a file, and run `~/thoven/agent-skills/scripts/check-skill-routes.sh --workflow` and `~/thoven/agent-skills/scripts/workflow-blocks.py check` on that file. Done when both exit 0 on the read-back; a folded label means a missing blank line.

## Writing or improving a prompt

A prompt for another session or agent, or one pasted to improve, is not a ticket. The goal is a prompt a current model runs well. Write or check it against [references/prompting-frameworks.md](references/prompting-frameworks.md), "What a prompt for a current model holds" and "What to cut", and take its skills from [orchestrate's skill index](../orchestrate/references/skill-index.md). For a pasted prompt, list the gaps and the cuts, use `/decisions` when several open calls need a pick, and redraft once the user picks, in the original voice. Done when the prompt opens with its goal and ends on a done-condition its reader can check.
