---
name: simplify
description: "Simplify code by deleting unnecessary concepts, state, indirection, and work while keeping real features and public contracts."
---

<!-- Upstream: https://skills.kitlangton.com/skills/simplify/SKILL.md (sha256: 61c4d63e56a2b0c8436596e5e19e8d3df29209325e77cde5166c9e038ac7e6da, captured 2026-12-10). Light Thoven adaptation: links /swarm and /check-build for verification. -->

# Simplify

Reduce concepts, state, indirection, and work — not just line count. Preserve real capabilities, public interfaces, error behavior, and lifecycle guarantees (removing a feature is a human product call, never a cleanup).

## Tactics

- **Compose `/swarm` on big scopes:** For PRs, subsystems, or whole-codebase passes, fan out disjoint `/swarm` lenses — dead code & single-use wrappers, derivable/duplicate state & flags, reimplementing existing repo/framework primitives, leaky APIs/parameter sprawl, hot-path wasted work, and an inversion lens (*"how do we delete 40–50% of this while keeping the exact same behavior?"*) — judged by a single lossless skeptic pass on a strong model against real callers and tests.
- **Inspect fresh, not just the last diff:** On repeat passes, read current files and callers fresh so fixes that exposed new redundancy get caught.
- **Reject complexity-shifting churn:** Skip cosmetic rewrites and edits that just push complexity into a neighboring file. A clean pass with zero edits is a great result.
- **Prove behavior stayed intact:** After each batch, rerun the tests the change reaches and the gates (`thoven-check`), and prove each journey it reaches as `/check-build` says; report anything you couldn't prove.
