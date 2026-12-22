# Learnings — qa-design

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-03 — Read the widths between the frames

> reflect · 2026-12-03 · 34b5a095 · skill-gap · applied · seen 1

**What happened.** At 18:23 Andres said the Create account layout "breaks into mobile too fast". A lint round chose 560, 768 and 640 breakpoints with no design behind them, and production clipped "Myself" to "Mysel" at about 536px.
**Why.** Step 1 screenshots only the persona devices, 390 and 1280, which are the frames' own widths; the breakpoints live between them. A lint round's breakpoint change was not treated as a visual change, so no design read ran.
**What changed.** A Pitfalls line: screenshot the widths between a surface's frames (about 430, 536, 768, 1024), and treat a diff that moves a breakpoint or computed size as visual.

## 2026-11-30 — Read what assistive technology hears

> reflect · 2026-11-30 · THV-2104 · skill-gap · applied · seen 1

**What happened.** The 2026-11-21 staging QA for THV-2003 found five bugs already in production (THV-2104), each confirmed by a test that failed on main: the screen reader heard "1 teachers loaded", answer-field labels typed in capitals as their accessible name, a booking dialog description told signed-in parents to create an account, a Confirm note box had no character counter, and a "Pick a teacher below" line had nothing below it.
**Why.** The Lenses table had no accessibility row, so the walk caught these by chance.
**What changed.** Pitfall: on every state judged, accessible names match the visible words, live regions read right for 1 and N, and a dialog's description fits the viewer.

