# Learnings — visual-artifacts

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-03 — a page in a Rex pane opens zoomed in; reset the zoom on every open

**What happened.** Andres: "why is the artiffact opening in such a weird way its so zoomed in ... it keeps happening". `where-we-are.html` opened at 5x, 61 CSS px wide.
**Why.** terminal-browser saves a zoom for each file path. When a new pane goes from its placeholder size to its real size, the app multiplies the page zoom and saves the result. Each reopen compounds it. No flag sets the zoom.
**What changed.** `references/delivery.md` opens the pane with `rex run --json`, then sends `ctrl+0` to it, which returns the page to 1x and clears the saved zoom. Its done line now says "at 1x".

---

## 2026-11-30 — the first screen is the picture; 150 words a section, checked

> reflect · 2026-11-30 · 1c87b338 · correction · applied · seen 23

**What happened.** A pendulum. The 11-12 instructions rewrite answered a 22,138-word decisions log with literal rules (rulings quoted, exactly as wide as his words, logged verbatim), and the 11-09 and 11-27 budget cuts removed the brakes ("nothing is drawn until he says yes", stay in the current mode) while keeping the accelerators. Across 23 sessions his raw dictation landed in specs, tickets and briefs (1c87b338, 26f69803), his analogies were built literally (01a20a6a), engineering detail went to him as questions (1c87b338, 96ab14f6), and brainstorms turned into work (0ed692bc, 6b300bb1).
**Why.** Pages read as text: six recent pages ran 1,503 to 9,024 visible words, one opened on a sentence headline and text chips, and tables stood in for pictures. The skill had no word budget, step 5 skipped any render check, and recipes' "Evidence and limits" added caveat paragraphs to every page. Main had found the fix on 11-18 (dda79c0e: 150 words a section) but it never reached the skill.
**What changed.** The look: the first screen is the main visual and a section holds at most 150 visible words. `scripts/finish.mjs` prints each section's visible words (diagram labels, scripts and styles not counted) and fails a section over 150; an empty file is refused (exit 2). `scripts/finish.words.test.mjs` covers the empty, passing and failing pages. Recipes' "Evidence and limits" is one footer line. The findings Pitfall is one picture per cause, his note numbers as labels.

---

## 2026-11-30 — a findings page groups by cause, in journey order

> reflect · 2026-11-30 · 1c87b338 · skill-gap · applied · seen 1

**What happened.** A diagnosis page gave each of Andres's notes its own box. Andres, 11-30: "a laundry list of boxes and a lot fo it is talking about the same thing… create like chemical groups of the things that overlap". On 11-29 the sign-up QA sheet was "not sectioned by… the actual flwo".
**Why.** `references/recipes.md` has no findings recipe, and "Explain a fact once" did not stop one box per note.
**What changed.** Pitfall: one picture per cause, his note numbers as labels, causes in journey order (reworded 2026-11-30 from "one card per cause… one Go / Change / Not now per cause", which kept the page text-first).
