# Agent skills repo

- `skills/dev/`: Thoven engineering and personal-dev workflow.
- `skills/exec/`: executive assistant, outreach, CFO, fundraising.
- `archive/`: retired skills (`SKILL.md.archived` only), never installable. See `archive/README.md`.

Nested BE/FE skills (one name, two workflows): `publish`, `orchestrate`, `prompt-generator`. Detect Rails or Next.js and load only the matching `references/` file.

This repo takes no PRs and runs no CI: commit exact paths in a worktree cut from `origin/main`, `git push origin HEAD:main`, then reinstall (README). Never copy third-party npx or plugin skills into this repo.

## How we write

Everything an agent reads (skills, the law, CLAUDE.md, DESIGN.md, briefs) follows these rules. Agents write it; use `writing-for-agents` and poteto-mode's "Authoring a skill" playbook.

- Teach how to do the work. A check belongs in code (the law's "A rule carries its check"), and the doc names it in one line.
- Be strict. Write the number or the named thing: "under 300 ms", "`ThovenDialog`". Never "reasonably", "where appropriate" or "tasteful": the agent cannot act on them. Where context should decide, name what to weigh instead of a fixed answer.
- Say when a rule applies and why, a clause each, unless its words already say it. A rule with its reason extends to cases nobody wrote down.
- Every line changes what the agent does. Cut what the agent already knows or does unasked: re-checking mid-task, writing out its reasoning, reviewing each step.
- Subtract before you add. A new rule names the rule it replaces, and a rule that a principle already covers is deleted. Each rule and fact has one home; other files point at it, a standards doc by heading, and never copy it. Values live in code, and docs name them.
- "Always" and "never" state scope: the rule has no exception. A rule carries its weight in its reason, never in IMPORTANT, MUST, CRITICAL, capitals or bold.
- One job per skill, named verb-object: `check-build`, `qa-product`.

## Skill shape

- `SKILL.md` is a router of about 80 lines. Each branch loads one file from `references/`, named by its trigger.
- Build the feedback loop first: name the command that goes red when the work is wrong.
- Give each part its goal, its reason and a "Done when" the agent can check. Number steps only where their order or completeness matters.
- Offer a subagent where it pays (an independent context, parallel work); never mandate one or fix its role. An unattended run names how it reports a broken environment.
- Report, then stop. One root cause is one finding, with every location.
- A repeated mechanic is a script in the skill folder; the prose says when to run it.
- Before it lands, run the skill on 2 or 3 real prompts with and without it, and keep it only if the run with it is better.
