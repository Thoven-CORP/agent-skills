---
name: swarm
description: "Fan out N parallel workers, drain them, and return one report. Use for /swarm, 'swarm this', 'Both' or 'verify both repos', parallel coverage, races, gauntlets and exploration, and any check split across workers that run on remote checkouts (the Mac mini's test mirrors) at pinned SHAs."
---

# Swarm

## Start

Open a todolist with one entry per phase before launching anything.

1. Frame
2. Fan out
3. Aggregate
4. Report

## Phase A: Frame

1. State the done predicate and the artifact or report the swarm must return.
2. Choose the shape. Partition into slices, race N workers on identical briefs, or mix both. For a race or mixed shape, declare `first pass`, `rank all`, or `best-of` before spawning.
3. Pick the worker `model` and `effort` from the `swarm workers` row of `~/.claude/pstack-models.md`, and set both on each Agent call. A worker whose slice needs judgment takes its tier from that file's Difficulty tiers instead. For a model race, name each arm's model up front. If the Agent tool rejects a model, use the closest model in the same tier and say so.
4. Give each worker its own writable output when it writes. When the swarm verifies a dispatched build, each worker posts to that build's thread; no output file. When workers verify or measure commits, each brief names the exact SHAs. A measurement brief also names the method (sample count, what one sample is, order). The worker records both in its result.

## Phase B: Fan out

Spawn all N workers in one message with the Agent tool, `subagent_type: "general-purpose"`, and the step 3 `model` and `effort`. A worker that edits files gets `isolation: "worktree"`. A worker that reads or checks runs in place.

When a worker must start from a non-default pushed branch, its brief tells it to check out that branch first.

Every brief stands alone. Include the goal, scope, exact slice or race arm, how to verify, and what to report. Reports use `PASS`, `ISSUES`, or `BLOCKED` with evidence. For a dispatched build, each is one `kind=check` reply in the build's thread (`--as builder`, SHAs and method in it), and the worker's final message is the verdict and the reply id. A worker that can prove a defect reports `ISSUES` and lists every issue it can prove, not only the first.

If a worker drops out, proceed with N-1 and note it.

A worker stops every watcher and background command it started before it sends its final report. Main stops each worker as soon as that report lands, so none keeps waiting after it is done (2026-11-08: one kept a watcher running for 10 hours after reporting).

## Phase C: Aggregate

Read the terminal results. Drop a result that does not record the SHAs and method its brief names, and respawn that worker once. After a second miss, record a gap. A gap does not count as a pass. For coverage, every required slice needs a result. For a race, apply the selection rule declared up front. Use first pass, rank all, or best-of. Do not paste raw worker dumps.

## Phase D: Report

Return one consolidated in-chat report with a result table, issue one-liners, gaps or dropouts, and the race rule when used.
