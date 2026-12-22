# Learnings — thoven-branding

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-03 — "Find your teacher" is retired; the sign-up call is Start their journey

> reflect · 2026-12-03 · 34b5a095 · correction · applied · seen 1

**What happened.** The Create account headline "Find your kid's teacher" cited BRANDING.md §6 "Call. Find your teacher.", the Say-this row, and `retired_words.json`, which offered "find your teacher" as the replacement for browse and book-a-teacher. Andres rejected that framing three times: 05:53 "too marketplace heavy", 06:09 "no i dont lie free intro calls to find the rigth teaher", and 18:05 "not doing the marketplace again we have said this a couple of times".
**Why.** The lint taught the marketplace phrase as the fix for marketplace words, so every review reintroduced it.
**What changed.** Andres ruled 2026-12-03: drop "find your teacher" everywhere; the sign-up and conversion call is "Start their journey". `retired_words.json`: browse now says explore, book-a-teacher says start their journey, and a new find-your-teacher entry flags the phrase. Eval 5 checks sign-up copy that says it is flagged; eval 2 drops it as a replacement. BRANDING.md §6 and its Say-this row change in the frontend.

## 2026-12-02 — absorbs the interface-copy skill

> THV-2338 · skill directory · merge · applied

**What happened.** Andres ruled the third-party interface-copy skill (Writes and reviews interface copy) cut, merged into this one.
**Why.** Step 2 handed every Thoven string to it, so two skills had to load for one job and the generic one sometimes loaded alone.
**What changed.** `references/interface-copy.md` holds its rules (inventory, voice, strings, errors, undo or confirm, empty and status copy, detection patterns, review severity), trimmed of locale-file and translation steps Thoven does not use. Step 2 applies it; the description no longer names it.

---

## 2026-11-30 — a counted meeting is a session

> reflect · 2026-11-30 · 8b889f9b · correction · applied · seen 1

**What happened.** On stamp bank batch 1 (11-25), Andres: "it says lessons instead of sessions". The lint exited 0 on "Second lesson", "10 lessons" and "50 lessons".
**Why.** `references/plain-copy.md` points at frontend `design/lexicon/LEXICON.md`, but `retired_words.json` carried only `makeup-refund` from it.
**What changed.** New `counted-lessons` lint entry: a number or ordinal before "lesson(s)" says session(s), citing LEXICON Session, with `test_word_lint.py` cases (red before the entry, green after). Step 4's Kept list names a count of arrangements as a valid keep.

## 2026-11-23 — copy proposals point at the middle-dot rule

> reflect · 2026-11-23 · 394e3ae6 · ff695349 · dda79c0e · broken-rule · applied · seen 4

**What happened.** Middle-dot separators reached Andres in three sessions, the last a day after thoven-designer's Paper check landed.
**Why.** Copy proposals went through this skill, which had no pointer to `DESIGN.md`'s rule.
**What changed.** `references/plain-copy.md`, Voice, gains one pointer line to frontend `DESIGN.md`, "Copy — never join metadata with a middle dot". The lesson's history is thoven-designer LEARNINGS 2026-09-25.

## 2026-11-05 — one screen names each thing once

> reflect · 2026-11-05 · e55ecd26 · 01a19d39 · skill-gap · applied · seen 2

**What happened.** Screens repeated one phrase across header, toolbar and buttons. Andres: "help the teacher get to know" (e55ecd26) and "all students like 5 times" (01a19d39).
**Why.** Review read each line alone, so a phrase that was fine in every slot ran four times on the screen.
**What changed.** Step 2 now has a bullet: read the header, subheader, toolbar and buttons together and keep each phrase in one place.

## 2026-10-31 — parent-facing copy is warm, short, and accurate

> reflect · 2026-10-31 · 7c3d7896 · 39a12a43 · e55ecd26 · correction · applied · seen 3

**What happened.** Andres: "ensure the copy is warm for parents… we should not flood parents with overly verbose details and scary words."
**Why.** The copy was drafted without this skill loaded.
**What changed.** Logged. Tune the description to name parent-facing in-app and component copy at seen 2.
2026-11-05: Thoven copy reached Andres again with no branding pass because better-writing or no-ai-slop loaded instead (39a12a43, e55ecd26). The description now front-loads emails, parent notices and in-app text, and fires before any Thoven copy reaches Andres even when another writing skill loaded.