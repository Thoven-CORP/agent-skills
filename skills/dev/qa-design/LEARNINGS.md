# Learnings — qa-design

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-11-30 — Read what assistive technology hears

> reflect · 2026-11-30 · THV-2104 · skill-gap · applied · seen 1

**What happened.** The 2026-11-21 staging QA for THV-2003 found five bugs already in production (THV-2104), each confirmed by a test that failed on main: the screen reader heard "1 teachers loaded", answer-field labels typed in capitals as their accessible name, a booking dialog description told signed-in parents to create an account, a Confirm note box had no character counter, and a "Pick a teacher below" line had nothing below it.
**Why.** The Lenses table had no accessibility row, so the walk caught these by chance.
**What changed.** Pitfall: on every state judged, accessible names match the visible words, live regions read right for 1 and N, and a dialog's description fits the viewer.

