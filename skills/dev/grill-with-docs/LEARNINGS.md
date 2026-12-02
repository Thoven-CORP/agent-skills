# Learnings — grill-with-docs

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-02 — grilling's rounds live here

> THV-2338 · skill directory · merge · applied

**What happened.** Andres ruled the third-party `grilling` skill cut, merged into this one.
**Why.** This skill already overrode its question format and its "the decisions are the user's", so what stayed in `grilling` was the design tree, the frontier, the recommended answer and the done rule.
**What changed.** A Rounds section carries those, with the AskUserQuestion format and the engineering-choices rule folded in. The handoff to `grilling` is gone.

---

## 2026-11-30 — the agent owns engineering choices; he gets shape and tradeoffs

> reflect · 2026-11-30 · 1c87b338 · correction · applied · seen 23

**What happened.** A pendulum. The 11-12 instructions rewrite answered a 22,138-word decisions log with literal rules (rulings quoted, exactly as wide as his words, logged verbatim), and the 11-09 and 11-27 budget cuts removed the brakes ("nothing is drawn until he says yes", stay in the current mode) while keeping the accelerators. Across 23 sessions his raw dictation landed in specs, tickets and briefs (1c87b338, 26f69803), his analogies were built literally (01a20a6a), engineering detail went to him as questions (1c87b338, 96ab14f6), and brainstorms turned into work (0ed692bc, 6b300bb1).
**Why.** `grilling` says the decisions are the user's and asks the whole frontier by dependency, not altitude; Pitfall 1 limited items to what he pasted; Close logged his words.
**What changed.** Session gate: the agent owns engineering choices (data, states, layout counts, defaults) and states each in one line; he gets only the shape and the tradeoffs, taught in plain words with a picture. Pitfall 1: questions serve his goal, his examples illustrate. Pitfall 2 and Close: rulings and answers in plain words with the date; the Log paraphrases.

---

## 2026-11-30 — with no ticket, a grill is a brainstorm

> reflect · 2026-11-30 · 0ed692bc · correction · applied · seen 1

**What happened.** With no ticket, the agent said "The grill skill wants a THV issue… running it as a pure brainstorm", then "I'm using only your words for the questions below" (Pitfall 1), turned his button example into a sizing-rule question, and reached for Paper. Andres: "i gave you examples dont over index", "I'm setting up a brainstorm".
**Why.** Pitfall 1 read as "use only his words", so his examples became items, and nothing said a brainstorm writes nothing. A first fix (propose a planning ticket and gate on it, after b82cef24's THV-2267) pushed the same session further toward work and was reversed before commit.
**What changed.** Pitfall: no issue means a brainstorm: skip the gate, ask, write nothing. Pitfall 1 now says questions serve his goal and his examples illustrate it.

## 2026-11-30 — every grill round goes through AskUserQuestion

> reflect · 2026-11-30 · 1c87b338 · broken-rule · applied · seen 7

**What happened.** Rounds went out in `grilling`'s ❓ prose format, so Andres typed reply codes ("16 yes, 17 yes") and asked "use the ask question tool" (1c87b338 11-28, 894b7150 11-26, 394e3ae6 11-24). In 1c87b338 and 4530f269 the question box hid the table above it.
**Why.** The handoff passed control to `grilling` without overriding its format, and 4f6a769ce cut andres-mode's "Grill rounds go through the tool too". andres-mode LEARNINGS 2026-10-16 records the same loss.
**What changed.** Session gate: every round goes through AskUserQuestion, at most four per call, tables inside the question's body or preview. A `grilling` override is an open Ask if this fails again.

## 2026-11-23 — grill answers map to exit lines before the build

> reflect · 2026-11-23 · 6b300bb1 · 5320f873 · 5215583e · 5e29c701 · skill-gap · applied · seen 4

**What happened.** Grill answers were lost before the build. Andres: "I said it super clear in the grill"; "you barely grilled me… didn't confirm".
**Why.** Close wrote the Spec and the Log but never tied each answer to where it lands and the exit line that checks it.
**What changed.** Close shows a table (answer, change, where it lands, exit line) and builds only after he confirms it. The andres-mode "Product thinking" pointer is a separate edit.
**2026-11-30 (reflect, 8b889f9b, success).** The table worked: eight answers went into spec, log and build plan with their exit lines and were confirmed, and the labs that followed drew "Other than that this looks good." Keep Close as written.

## 2026-11-12 — Close writes the Spec and a Log entry

> instructions rewrite · 2026-11-12 · meta-analysis · ruling · applied · seen 1

**What changed.** Close rewrites the Spec or Architecture section in place and logs his words, the question and the rejected options; `to-spec` left the chain.
**Why.** Passport's spec reached 110,674 words with history inside every row.
Pointer: `releases/2026-11-12-instructions-rewrite.md`.

## 2026-10-31 — a confirmed ruling is written before the next task

> reflect · 2026-10-31 · d041edf0 · correction · applied · seen 1

**What happened.** Andres asked for a grill to update Linear natively, the same way a dispatch event does.
**Why.** The skill finished `Writes to:` and left the ruling in the conversation.
**What changed.** Close runs workspace `update THV-n grill` in the turn he confirms. The decision id is read back.

## 2026-10-08 — Grill scope is the Project plus his paste

> reflect · 2026-10-08 · memory:feedback_brainstorm_scope_is_project_plus_paste · 39a12a43 · correction · applied · seen 2

**What happened.** In the Live Lesson Portal brainstorm the agent put "audio modes" on the list from an old Notion signal, grilled Andres on it and proposed a retest. He had already resolved it: "this is not the item we are brainstorming".
**Why.** The agent's own research list leaked into a scope he had set as "the scope is in the project and in the things I pasted".
**What changed.** Pitfall line: re-derive the item list from the Project description and his paste before each round. When his numbering seems to point outside that scope, map it to the in-scope item.
**2026-10-22 (reflect).** Seen again in 39a12a43 on 10-19, a grill round on his feedback: "q7) I am a bit confused by this question what does this relate to… q8) no, this was not part of the feedback." The Pitfall line now also says the agent's own findings go in a separate list labelled as its own.

## 2026-09-14 — Read prior rulings before asking

> reflect · 2026-09-14 · memory:feedback_read_prior_rulings_before_grilling · correction · applied · seen 2

**What happened.** The THV-502 grill re-asked the Library "copy vs one shared file" fork as if open. Andres had weighed both options in a 2026-09-10 Codex session, ruled ("I think A is best and we can work on getting to the first principles build after"), and the ruling sat in the Linear Project description. He pointed it out twice. On 2026-10-11 it repeated: three rounds on a notes reminder that P5 and P18 in THV-1161 had settled. "We have already spec'd this out before... This was already decided."
**Why.** Ledger files often record only the conclusion, so the fork looks open when the weighing already happened.
**What changed.** Pitfall line: read the Project description and parent decisions, grep transcripts (`~/.codex/sessions/`, `~/.claude/projects/`) and Mem0 for the option names, quote the ruling with its date, and ask only what sits inside or downstream of it.