# Learnings — prompt-generator

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-02 — Skills come from orchestrate's index; dead paths gone

> THV-2338 · 2026-12-02 · skill directory ruling · applied · seen 1

**What happened.** Both engines kept their own skill mapping tables, which named cut skills (`/accessibility-check`, `/mobile-audit`, `/safe-migrate`, `/security-review`), and pointed at `templates/`, `history/` and a Replit memory path that do not exist here.
**Why.** Andres ruled every dev skill routed, kept or cut (skill directory, 2026-12-02); orchestrate holds the one routing index.
**What changed.** Phase 2d in both engines picks skills from orchestrate's skill index. The templates live in `references/<side>-templates/`, the frameworks in `references/<side>/prompting-frameworks.md`, and the save-to-history phase is gone. The backend research example names Render, not Replit.

---

## 2026-11-23 — future-improvements retired

> reflect · 2026-11-23 · e2ee8938 · skill-gap · applied · seen 1

**What happened.** The Research row named `/future-improvements` as its post-work skill.
**Why.** Spec S32 (2026-11-23) retires the skill under the law's "Own what you find".
**What changed.** The Research row in references/backend.md has no post-work skill.

---

## 2026-11-12 — Feature chain drops to-spec and writing-plans

> instructions rewrite · 2026-11-12 · meta-analysis · ruling · applied · seen 1

**What changed.** The feature chain is `/grill-with-docs → /architect → /to-tickets`; the PRD/Spec row points at `/grill-with-docs`.
**Why.** `technical-spec-generator` and `to-spec` left the chain.
Pointer: `releases/2026-11-12-instructions-rewrite.md`.
