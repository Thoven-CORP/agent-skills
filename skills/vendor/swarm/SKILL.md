---
name: swarm
description: "Run a multi-stage parallel swarm: optional pre-scout, parallel cheap workers across disjoint lenses or slices, one lossless strong synthesis pass, and optional post-review spikes. Use for /swarm, 'swarm this', 'Both' or 'verify both repos', parallel coverage, races, gauntlets, exploration, and checks split across workers or remote checkouts at pinned SHAs."
metadata:
  internal: true
---

<!-- Upstream: https://skills.kitlangton.com/skills/swarm/SKILL.md (sha256: 3ea508e555674a988757d1b740bb6169f5a541770c1cf861200fe1661cefbd8b, captured 2026-12-10). Adapted for Thoven / Claude Code + poteto-mode: maps Code Mode agent() and llm() to Claude Code Agent tool + disk artifacts (or Code Mode / workflow runner where available), reads ~/.claude/pstack-models.md for tiers, and keeps race modes, dispatched-build board-thread check replies, SHA/method discipline, and process cleanup. -->

# Swarm

Spend cheap parallel compute for breadth across **disjoint** angles, then one strong lossless pass for truth. In a harness with Code Mode or a workflow runner, run the pipeline inside a single script so intermediate worker dumps stay on disk instead of bloating the main session. In Claude Code, spawn parallel workers with the `Agent` tool, have each worker write its raw report to disk (under a scratch or artifacts folder), and pass the raw file paths straight to the strong synthesis pass.

## Frame (before launching anything)

1. State the done predicate and the artifact or report the swarm must return.
2. Choose the shape: disjoint lenses/slices, a race of N workers on identical briefs (declare `first pass`, `rank all`, or `best-of` up front), or a mix of both.
3. Pick `model` and `effort` from `~/.claude/pstack-models.md` and set both on each `Agent` call:
   - Stage 0 scouts and Stage 1 cheap workers: `swarm workers` row (`sonnet` / `medium`).
   - A slice that requires deep judgment: its tier from `~/.claude/pstack-models.md` Difficulty tiers.
   - Stage 2 lossless strong pass: synthesis / substantive review tier (`opus` / `high`).
   - For a model race, name each arm's model up front. If the `Agent` tool rejects a model, use the closest model in the same tier and say so.
4. Give each worker its own writable output path when it writes (`artifacts/.../worker-<name>.md` or scratch). When verifying a dispatched build, each worker posts a `kind=check` reply to that build's board thread (`--as builder`, SHAs and method included) instead of writing an output file. When workers verify or measure commits, each brief names the exact SHAs (and method: sample count, what one sample is, order).

## Pipeline (Stage 0 and Stage 3 are optional; Stage 2 always runs)

1. **Stage 0 — Optional pre-scout (walking in cold):** When you don't yet know what the real tracks are, spawn 3–5 quick read-only scouts (`subagent_type: "Explore"`, `swarm workers` tier) in one message to map the terrain, then synthesize the concrete list of disjoint tracks for Stage 1.
2. **Stage 1 — Parallel deep swarm (`0`–`30` workers):** Scale worker count to real unknowns (skip the swarm when a few files or one query settle it). Launch all workers in one message on the `swarm workers` tier (`subagent_type: "Explore"` for read-only; `subagent_type: "general-purpose"` with `isolation: "worktree"` for workers that edit files; tell workers starting from a non-default pushed branch to check it out first) across non-overlapping lenses: prior art & postmortems, primary source & specs, correctness & edge cases, simplify / delete half, API & boundaries, adversarial / negative search, live data & economics, physical floor, hot-path perf & UX torture, or 1–2 wildcards. Write every raw report to disk (`artifacts/.../worker-<name>.md`), or post `kind=check` in a dispatched build's thread. Every brief stands alone (goal, scope, slice/arm, how to verify, report `PASS` / `ISSUES` / `BLOCKED` with evidence, list every provable issue rather than stopping at the first).
3. **Stage 2 — One lossless strong pass:** Feed all raw worker report files straight into **one strong model** (`opus` / `high`) without summarizing or pre-filtering them. Have it drop any result missing the SHAs or method its brief named (respawn once; after a second miss, record a gap — a gap never counts as a pass), spot-check high-impact fast-worker claims against real files/numbers, resolve contradictions, apply the declared race rule if used, and emit one consolidated synthesis (result table, issue one-liners, gaps/dropouts, and any open hypotheses or spikes to test).
4. **Stage 3 — Optional post-review verification / prototype / profile swarm:** When Stage 2 surfaces load-bearing guesses, risky fixes, or performance claims, fan out another parallel worker wave to run cheap spikes, prototypes, benchmarks, or profiles against the real system. If measurements contradict the synthesis, feed the results back to the strong model once to revise. Stop as soon as nothing real turns up.

## Rules

- **Keep worker outputs compact:** Concrete numbers, `file:line` or URLs, and contradictions up front; leave raw dumps on disk rather than pasting them into chat.
- **Respect harness limits and partial failures:** Keep concurrency bounded (at most ~16 concurrent workers in Code Mode; smaller focused waves in Claude Code) and handle failures cleanly — if a worker drops out, proceed with N-1 and note the gap so one failure never drops the batch.
- **Never pre-filter for the strong pass:** Pass the complete worker outputs so the synthesis catches contradictions.
- **Never report unverified fast-worker claims:** Even for a 1-worker lookup or scorecard, never echo a fast worker's numbers, quotes, or comparisons straight to the user without gating them through the strong pass or verifying the raw source files yourself.
- **Clean up background processes:** Every worker stops every watcher and background command it started before sending its final report, and main stops each worker as soon as its report lands.
