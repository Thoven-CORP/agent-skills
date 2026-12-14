# Learnings — prompt-generator

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-02 — One writer of why, done and Checks

> THV-2339 · 2026-12-02 · workflow-first briefs · applied · seen 1

**What happened.** Two engines each classified the task, ran a research swarm, kept agent tables and capped skills at two before and two after, while orchestrate and the ticket already held the workflow.
**Why.** A ticket's Workflow is written at cut: orchestrate picks the steps, and the ticket's own words are the only thing left to write (THV-2339).
**What changed.** SKILL.md writes each step's why and done lines and one Check per exit criterion. frontend.md, backend.md and global-extra are deleted; repo-facts.md keeps the repo facts; every template gains Workflow and Check sections and the COPPA lines are gone.

---

## 2026-12-02 — Skills come from orchestrate's index; dead paths gone

> THV-2338 · 2026-12-02 · skill directory ruling · applied · seen 1

**What happened.** Both engines kept their own skill mapping tables, which named skills the directory cut, and pointed at `templates/`, `history/` and a Replit memory path that do not exist here.
**Why.** The skill directory (2026-12-02) set every dev skill as routed, kept or cut; orchestrate holds the one routing index.
**What changed.** Phase 2d in both engines picks skills from orchestrate's skill index. The templates live in `references/<side>-templates/`, the frameworks in `references/<side>/prompting-frameworks.md`, and the save-to-history phase is gone. The backend research example names Render, not Replit.

---

## 2026-11-23 — future-improvements retired

> reflect · 2026-11-23 · e2ee8938 · skill-gap · applied · seen 1

**What happened.** The Research row named `/future-improvements` as its post-work skill.
**Why.** Spec S32 (2026-11-23) retires the skill under the law's "Own what you find".
**What changed.** The Research row in references/backend.md has no post-work skill.

---

## 2026-11-12 — Feature chain drops to-spec and the spec-stage plan

> instructions rewrite · 2026-11-12 · audit · ruling · applied · seen 1

**What changed.** The feature chain is `/grill-with-docs → /architect → /to-tickets`; the PRD/Spec row points at `/grill-with-docs`.
**Why.** `technical-spec-generator` and `to-spec` left the chain.
Pointer: `archive/releases/2026-11-12-instructions-rewrite.md`.
