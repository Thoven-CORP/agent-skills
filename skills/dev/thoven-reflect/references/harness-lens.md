# Harness lens

A standing check on every proposed edit, from Anthropic's "Unhobbling agent harnesses" (claude.dev, 2026-12-08, https://claude.dev/blog/unhobbling-agent-harnesses/). It asks whether a line still earns its place now that current models check their own work, reason natively and delegate unasked; the post gives each check's reason. Apply it to the guidance a finding cites and to the edit you propose; an edit that fails a check is rewritten before synthesis.

| Check | Ask of the passage |
|---|---|
| Ritual | Does it tell the agent to re-check or review mid-work instead of checking finished work against a done-condition? |
| Done | Is there a checkable done-condition, and does a failed check go back with its specific failure and a retry cap? |
| Booster | Does it lean on IMPORTANT, MUST, CRITICAL, caps or "be extra careful" for effort? |
| Scripted reasoning | Does it ask the agent to write out its reasoning or think in tags? |
| Goal, not steps | Goal, reason and done-condition, or hand-holding? Are steps numbered where their order does not matter? |
| Outdated | Would a current model do this unasked? |
| When and why | Does a kept rule say when it applies and why? |
| Pre-decided judgment | Does it fix in advance what context should decide? |
| Tools | Does it route to an overlapping single-purpose tool, and does each narrow tool enforce a boundary or have test evidence? |
| Delegation | Does it mandate delegation or fixed roles instead of saying when delegation pays? |
| Resources | Does it hide a real limit or set one too small for the task? Are the stops to avoid named, with required approvals kept? |
| Effort | Was the line added to fix shallow work that a higher effort setting would fix? |
| Problem reports | Does an unattended run have a named way to report a broken file, credential or tool? |

A line added after a real failure (a LEARNINGS entry or a commit naming an incident) is cut only with evidence that the failure no longer happens or that another home holds it.

The lens does not override the law, `andres-mode` or this skill. Where it conflicts with one of them (a fixed reviewer panel, say), the finding goes to Ask with the quote from each side.
