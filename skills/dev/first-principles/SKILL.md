---
name: first-principles
description: "Break through an apparent tool, API, or library limit by reasoning from first principles instead of settling for a workaround."
---

<!-- Upstream: https://skills.kitlangton.com/skills/first-principles/SKILL.md (sha256: 70e93d1b0ed75ee3d1b00701b311cb272b551ce2b069582540f5407ad55d1d2e, captured 2026-12-10). Light Thoven adaptation: routes subagent tiers through ~/.claude/pstack-models.md and maps measure-change-measure loops to /benchmark-checklist and /prove-claim. -->

# First principles

A "can't" is a hypothesis, not a fact. Before accepting a limitation, find the layer where it actually lives, then decide from evidence whether to work within it, go under it, or rebuild that layer.

Reference case (Hex, Oct 2026): "Parakeet has no custom vocabulary" looked final. Reading NVIDIA's phrase-boosting paper and transcribe.cpp's decoder showed greedy decode ends in a plain argmax on the host, so a gated logit boost for user terms was a few hundred lines with no retraining.

## 1. State the limitation precisely

Write one line: what we want, what blocks it, and who said it is blocked (docs, an error, an agent's assumption, folklore). Done when the blocker is a specific claim someone could check.

## 2. Research both ends of the timeline

Spawn 2–3 fast research subagents (`Explore`, `swarm workers` tier in `~/.claude/pstack-models.md`), one per angle:
- **Primary sources:** the actual source code, papers (recent and decades-old), specs, release notes.
- **Prior art:** how competitors and other projects solved it, and what users ask for in issues.
- **The mechanism:** trace the data path to the exact line where the limitation is enforced.

Done when you can point to the `file:line`, paper section or spec clause where the limit lives, or show that it doesn't exist.

## 3. Find the seam

Ask, in order:
1. Is the limit real, or only in the wrapper or API surface we use?
2. Is there a lower layer we control (decoder loop, raw buffers, protocol, build step) where the goal becomes easy?
3. Would a small purpose-built implementation beat the general one? Name what ours would do differently and the size of a first version. Agents make rewrites cheap; a from-scratch layer is a real option.

Done when you have 2–3 candidate approaches, including at least one that goes under or replaces the blocking layer.

## 4. Plan from evidence

Hand the research to one strong planning agent (`opus` / `high` per `~/.claude/pstack-models.md`) to synthesize a phased plan with a **measurable gate**: an eval, benchmark or test that decides go/no-go (use `/benchmark-checklist` and `/prove-claim` for measure-change-measure loops). Start with a short spike that proves or kills the riskiest assumption.

Done when the plan names the gate, the spike and the evidence behind the recommendation.

## 5. Recommend

Tell the user: the limitation, where it really lives, the recommended approach and why the evidence supports it, and the gate (use `/decisions` when walking open calls with Andres, and `/api-design` when shaping the new seam). Build the spike when the change is in your lane; bring anything outward or costly to the user first.
