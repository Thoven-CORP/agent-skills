# Learnings — api-endpoint

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-11-30 — the example uses railsFetch, the only fetch the frontend allows

> reflect · 2026-11-30 · 1c87b338 · skill-gap · applied · seen 1

**What happened.** A builder (agent-alane-B, in 1c87b338, 11-25) read this skill, whose only example called raw `fetch` and imported from `'./api'`, then had to open `raw-fetch-scan.test.ts` to find the real rule.
**Why.** The skill was copied in once (0bfaccfad) and never updated after `lib/api/boundary.ts` became the one place that calls `fetch`.
**What changed.** Quick Reference and example rewritten to the `railsFetch` and `railsJson` shape of `lib/check-in-notes-api.ts`; a Placement section points at `lib-placement-scan`, and the old Common Mistakes list is gone.
