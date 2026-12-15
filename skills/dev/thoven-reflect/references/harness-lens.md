# Harness lens

A standing check on every proposed edit, from Anthropic's "Unhobbling agent harnesses" (claude.dev, 2026-12-08, https://claude.dev/blog/unhobbling-agent-harnesses/). It asks whether a line still earns its place now that current models check their own work, reason natively and delegate unasked. Apply it to the guidance a finding cites and to the edit you propose; an edit that fails a check is rewritten before synthesis.

| Check | Ask of the passage | The post says |
|---|---|---|
| Ritual | Does it tell the agent to re-check or review mid-work instead of checking finished work against a done-condition? | "Avoid redundant verification instructions or intermediate quality review steps." |
| Done | Is there a checkable done-condition, and does a failed check go back with its specific failure and a retry cap? | "Run checks on finished work against clear completion criteria." / "Send specific verification failures back to Claude, and limit retries." |
| Booster | Does it lean on IMPORTANT, MUST, CRITICAL, caps or "be extra careful" for effort? | "Avoid boosters (IMPORTANT, MUST, CRITICAL) and scripted reasoning." |
| Scripted reasoning | Does it ask the agent to write out its reasoning or think in tags? | "instructions that ask Claude to write out its reasoning may even cause a request to be declined." |
| Goal, not steps | Goal, reason and done-condition, or hand-holding? Are steps numbered where their order does not matter? | "Give Claude the goal, the reasons behind it, and completion criteria." / "Avoid prescribing steps unless their order or completeness matters." |
| Outdated | Would a current model do this unasked? | "Remove outdated rules." |
| When and why | Does a kept rule say when it applies and why? | "For the rules you keep, say when they apply and why." |
| Pre-decided judgment | Does it fix in advance what context should decide? | "That rule was decided in advance, so it could be wrong for a codebase with detailed docstrings." |
| Tools | Does it route to an overlapping single-purpose tool, and does each narrow tool enforce a boundary or have test evidence? | "Keep narrow tools that enforce a boundary or that testing shows are useful." |
| Delegation | Does it mandate delegation or fixed roles instead of saying when delegation pays? | "Tell Claude when sub-agent delegation is worthwhile." / "Avoid mandatory delegation." |
| Resources | Does it hide a real limit or set one too small for the task? Are the stops to avoid named, with required approvals kept? | "Show Claude the real time and token limits it should plan around." / "If Claude stops early, name the kinds of stops to avoid, but keep required approvals." |
| Effort | Was the line added to fix shallow work that a higher effort setting would fix? | "If work looks shallow, try higher effort before adding instructions." |
| Problem reports | Does an unattended run have a named way to report a broken file, credential or tool? | "In unattended runs, give Claude a tool to report problems with its task or environment" |

A line added after a real failure (a LEARNINGS entry or a commit naming an incident) is cut only with evidence that the failure no longer happens or that another home holds it.

The lens does not override the law, `andres-mode` or this skill. Where it conflicts with one of them (for example the house rule that "always" and "never" mark the rules that matter, or a fixed reviewer panel), the finding goes to Ask with the quote from each side. Re-fetch the post when its date changes; the lens follows the current version.
