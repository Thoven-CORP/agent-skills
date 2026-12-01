# Learnings — start-staging

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-11-30 — A pinned, verified start and an on-request stop

> reflect · 2026-11-30 · aa210942 · success · applied · seen 3

**What happened.** Three sessions ran the skill with no correction: aa210942 (2026-11-23) did "Shut staging down" with "drain check passed"; 4530f269 (11-25) was ready in 8 minutes, "signed in through the real login form… Holds: none left"; 1c87b338 had staging up on the branch by 03:31 on 11-28. Andres's 11-28 "Dude stop" was about QA planning after staging was up, not this skill.
**Why.** Start pins both SHAs, signs in through a real browser, releases its own hold and reports expiry with its timezone, and these runs used the 28e0fc401 tools table and rollback URL.
**What changed.** Nothing; keep the pinned, verified start and the Stop path as written.

