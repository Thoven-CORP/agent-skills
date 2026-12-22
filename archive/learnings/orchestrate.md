# Learnings — orchestrate

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-02 — Twelve workflow blocks and a second job

> THV-2339 · 2026-12-02 · workflow-first briefs · applied · seen 1

**What happened.** Nobody decided a ticket's workflow on purpose, so nobody could check it.
**Why.** The workflow is classified once at ticket cut and written into the ticket (THV-2339).
**What changed.** references/workflow-blocks.md holds twelve blocks; SKILL.md's second job classifies, matches blocks and writes the Workflow section; the schemas gain kind and workflow questions; `check-skill-routes.sh --workflow` gates the text.

---

## 2026-12-02 — One skill index; the playbook-design method folded in

> THV-2338 · 2026-12-02 · skill directory ruling · applied · seen 1

**What happened.** The frontend and backend routing tables, dispatch-work's skills table and prompt-generator's skill mappings each kept their own list, and they named cut and kept skills.
**Why.** The skill directory (2026-12-02) set every dev skill as routed, kept or cut; orchestrate holds the one routing index.
**What changed.** references/frontend.md and references/backend.md became references/skill-index.md (79 routed skills by family, with job, use for, not for, fires at). The schemas list only routed skills, and check-skill-routes.sh checks them against the index. The playbook-design method (pstack's, cut by the directory) is references/design-a-workflow.md, and the trail is the board thread.

---

## 2026-11-23 — future-improvements retired

> reflect · 2026-11-23 · e2ee8938 · skill-gap · applied · seen 1

**What happened.** The "Defer an improvement rather than build it now" route sent agents to `/future-improvements`, which logged found work to a file instead of fixing it.
**Why.** Spec S32 (2026-11-23) retires the skill under the law's "Own what you find".
**What changed.** The route row is gone from references/backend.md and evals/schemas/orchestrate-backend.json; the skill body is in archive/skills/future-improvements/.

---

## 2026-11-12 — Routing drops to-spec and the spec-stage plan

> instructions rewrite · 2026-11-12 · audit · ruling · applied · seen 1

**What changed.** Removed the `/to-spec` row; a builder's steps on one ticket are plain work in its Workflow; the feature chain ends at `/to-tickets`.
**Why.** Both were a second spec shape and a hidden brief.
Pointer: `archive/releases/2026-11-12-instructions-rewrite.md`.
