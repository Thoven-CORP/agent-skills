# Agent skills repo

- `skills/dev/`: Thoven engineering and personal-dev workflow.
- `skills/exec/`: executive assistant, outreach, CFO, fundraising.
- `archive/`: retired skills (`SKILL.md.archived` only) and old incident logs (`archive/learnings/`), never installable. See `archive/README.md`.

Nested BE/FE skills (one name, two workflows): `publish`, `orchestrate`, `prompt-generator`. Detect Rails or Next.js and load only the matching `references/` file.

This repo takes no PRs and runs no CI: commit exact paths in a worktree cut from `origin/main`, `git push origin HEAD:main`, then reinstall (README). Never copy third-party npx or plugin skills into this repo.

## How we write

Write for a capable colleague who is new to Thoven. Tell them what they cannot find in the code: what we are trying to do, what has bitten us, and what Andres prefers.

- Give the intent and the reason. Leave the method to the agent unless one exact order is the only safe one, as in a production deploy.
- If a rule must never break, build the check. The check's message is the documentation, so delete the prose.
- One home per fact. Before adding a line, remove one.
- One incident is not a rule. Fix the cause. Write something down only when it will happen again and the code cannot show it.
- A skill is short enough to read in a minute. If it needs a history, git has it.
- Before a skill lands, try it on two or three real tasks with and without it. Keep it only if it helps.

## Skill shape

- `SKILL.md` is a router of about 80 lines. Each branch loads one file from `references/`, named by its trigger.
- Build the feedback loop first: name the command that goes red when the work is wrong.
- Give each part its goal, its reason and a "Done when" the agent can check. Number steps only where their order or completeness matters.
- Offer a subagent where it pays (an independent context, parallel work); never mandate one or fix its role. An unattended run names how it reports a broken environment.
- Report, then stop. One root cause is one finding, with every location.
- A repeated mechanic is a script in the skill folder; the prose says when to run it.
- Before it lands, run the skill on 2 or 3 real prompts with and without it, and keep it only if the run with it is better.
