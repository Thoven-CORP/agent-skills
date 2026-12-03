# Learnings — andres-mode

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-03 — A bare skill call reviews the work in hand

> reflect · 2026-12-03 · 34b5a095 · correction · applied · seen 1

**What happened.** At 14:45 Andres typed `/review-animations` with no arguments, and the skill answered with its canned "I'm ready to review…" line. He had to ask "Any update?" 29 minutes later.
**Why.** The third-party skill opens by asking for a target, and nothing told main that a bare call from him means the work on the table.
**What changed.** A Pitfalls line: a skill he calls without arguments runs on the work in hand. To stay within the 2,300-word budget, the two ruling lines in Pitfalls merged into one, the status line lost its repeated "product words", and the work-session page bullet points at visual-artifacts' `references/delivery.md` instead of quoting it.

## 2026-12-03 — The performance hill-climb that worked

> reflect · 2026-12-03 · 34b5a095 · success · applied · seen 1

**What happened.** From 01:16 to 02:20 the arena on the Create account popup worked. The brief set a numeric bar and the look to keep. Main timed every candidate preview-to-preview on one harness on the mini, median of 3. Phase F dropped a graft that did nothing. Art drawn went from 37.1 s to 1.96 s, and the phone art to 84 KB.
**Why.** Each candidate was judged by one measured number on one harness, against a fixed look, so a graft with no effect showed up as no change.
**What changed.** Nothing; keep the pattern for a speed problem: a numeric bar plus the look to keep, one harness, median of 3, and every graft's effect measured or the graft dropped.

## 2026-12-03 — A speed claim names only what the measured run exercised

> reflect · 2026-12-03 · 34b5a095 · correction · applied · seen 1

**What happened.** At 03:02 a /teach answer said the popup fix raises the art's priority and warms it after load. The review found the priority boost does nothing and the warm-up never runs on public pages, and the 2 s figure was measured without either.
**Why.** The explanation listed every mechanism in the diff, and the measurement proved only one of them.
**What changed.** Hard rules, "Look before you claim or ask": a mechanism no measured run exercised is called unverified in the same sentence, as an unchecked fact is. It sits there rather than in Pitfalls because the file is at its 2,300-word budget.

## 2026-12-03 — A lab workaround for a loading symptom is a question, never a spec

> reflect · 2026-12-03 · 34b5a095 · skill-gap · applied · seen 1

**What happened.** At 14:41 a lab fix preloaded every piece of art on page mount, and it became "the real popup will need to do the same". The landing page then paid 2.3 MB before any tap.
**Why.** A workaround that hid a slow load in the lab was carried into the production plan as a requirement, with nobody measuring its cost on a real phone.
**What changed.** Nothing in SKILL.md. Treat a lab workaround for a loading symptom as a performance question to measure on qa-product's cheap-phone profile, never as a production spec.

## 2026-11-30 — a co-owner, not a stenographer: literal rules out, brakes back

> reflect · 2026-11-30 · 1c87b338 · correction · applied · seen 23

**What happened.** A pendulum. The 11-12 rewrite answered a 22,138-word decisions log with literal rules: "Andres ruled" only on his quoted words, a ruling exactly as wide as his words, every unnamed flag or surface a question to him, every clause an exit criterion, restates "in his words". The 11-09 and 11-27 budget cuts then removed the brakes ("nothing is drawn until he says yes", stay in the current mode) and kept the accelerators. The hook reprints Pitfalls after each compaction, and three of four were the literal rules. Result across 23 sessions: his dictation pasted raw into specs, tickets and briefs (1c87b338, 26f69803, THV-2220); his analogies built literally (01a20a6a); engineering detail put to him as grill questions (1c87b338, 96ab14f6, 3f13d556); brainstorms turned into subagents and Paper calls (0ed692bc, 6b300bb1). He asks to be taught in about 3 of 10 sessions.
**Why.** The rules cast him as the spec's author and the agent as its recorder. Nothing said to work out what he means, own the engineering detail, and bring him the shape and the tradeoffs.
**What changed.** Pitfalls: the quoted-"Andres ruled" line is cut; a ruling is as wide as what he meant, read back when ambiguous; his ask becomes exit criteria once he confirms the reading. Scope: each confirmed point of a build ask is an exit criterion; "A question is not a work order" merges into "Read the mode of the ask" (talk stays talk until he says build or go); "Restate before acting" is in your own words with analogies translated, then shape and tradeoffs, and nothing starts until he says yes; reversible work runs without asking only once he has asked for work. Delegation: fan-out only after he approves a plan. Replies: a table is reference, never the picture. Records and the Log paraphrase; his raw words stay in the session transcripts (Andres, 2026-11-30). Supersedes the 2026-11-12 Pitfalls and the 2026-10-25 "in his words" restate form.

---

## 2026-11-30 — a Dia page opens once, then refreshes

> reflect · 2026-11-30 · 1c87b338 · correction · applied · seen 2

**What happened.** Andres, 11-30: "can you also stop opening a new dia page for every leittle thing, You keep opening more tabs" (1c87b338, about 337 `open -a Dia` calls, 147 on 11-30). In 224f263a he said "dia is not needed".
**Why.** The work-session page bullet said "Open finished work in Dia the moment it lands, hard-reloaded… a later save updates the same tab". A shell `open` with a cache-busting URL opens a new tab every time, and visual-artifacts `references/delivery.md` (fixed 11-28) says the opposite: open once, refresh the known tab.
**What changed.** Replaced that sentence with a pointer to `delivery.md`: "Open a new artifact" once, then "Update an open artifact". Supersedes the 2026-11-05 "finished work opens itself, hard-reloaded" entry. The words it freed paid for this run's other rows.

---

## 2026-11-30 — close a wave before dispatching the next

> reflect · 2026-11-30 · 1c87b338 · correction · applied · seen 5

**What happened.** Main dispatched again each time an agent came back. Andres, 11-30: "pause and reconcile everything… you keep pushing ahead instead of cleaning everything up, showing me the plan" (1c87b338). Also 26f69803 ("can we stop adn reconcile everything that has changed"), 224f263a, 0ed692bc, 6b300bb1.
**Why.** Delegation said "independent units fan out at once" and nothing closed a batch; with the law's "Own what you find", every report chained a new dispatch.
**What changed.** Delegation's fan-out line gained: the next wave dispatches only after the last one is closed (changes on the work-session page, Linear updated, next units shown to him in order). No line removed; it extends the fan-out rule.

---

## 2026-11-30 — a flow few users reached is rebuilt in one pass

> reflect · 2026-11-30 · 1c87b338 · broken-rule · applied · seen 3

**What happened.** Sessions kept parallel old paths and adapters on a flow few users had reached. Andres, 11-30: "we're a pre-seed startup… you're oversaturated on this incremental build… Why are there two doors?" (1c87b338); "solve the premise that started the issues" (b82cef24); 03b9395b's production-count audit was "not what I wanted". Counter-case: core infra migrates later (ba0d2e89, 11-24).
**Why.** The law's "Subtract before you add" says to delete what a change replaces, but nothing said when a one-pass rebuild beats a gradual one, so sessions defaulted to adapters and defended them as main's own decision.
**What changed.** Scope and asks gained "Rebuild, don't layer": one deep module in one pass, replaced paths deleted in the same change, keeping an old path is a question with its cost in lines, core infrastructure (scheduling, money) migrates later. Paid for by the Dia sentence removed in this run.

---

## 2026-11-30 — subagent reports fold into the one page

> reflect · 2026-11-30 · b7e860dd · broken-rule · applied · seen 3

**What happened.** Main listed seven subagent report files to Andres: "Can you consllidate it into one report why do we have so many" (b7e860dd, 11-30). Ad-hoc briefs asked 15 subagents to write `report.md`, which the harness refused (26f69803, 3f13d556).
**Why.** "One canonical artifact per topic" covered main's page, not what subagents hand back.
**What changed.** "Evidence is short and visual" gained: a subagent returns its report as its final message and saves only evidence files; main folds those reports into the topic's one page and never lists them as files.

---

## 2026-11-30 — demo names spelled out; no legal counsel

> reflect · 2026-11-30 · 1c87b338 · broken-rule · applied · seen 3

**What happened.** Main, 11-30: "I will switch the demo teacher to Maya Chen (the real seed teacher)" (1c87b338), and the compaction summary carried it on. A review page told Andres to "ask counsel".
**Why.** Records said "Andres Martinez or real fixtures, never an invented name", so a seeded "Maya" read as allowed. Both rules lived only in frontend memory (`feedback_demo_names`, `project_no_legal_counsel`), which subagents never read.
**What changed.** Records' demo-data sentence is replaced: demo names are Andres, Toomy, Manolo and Pepe, and a Maya, Leo, Priya or Ava, even in a real seed, is renamed on sight. New line: "Thoven has no legal counsel: state the risk, recommend, Andres rules."

---

## 2026-11-30 — "I don't see it" opens what he is looking at

> reflect · 2026-11-30 · 4530f269 · correction · applied · seen 3

**What happened.** Andres: "I also dont see it in paper" (4530f269, 11-26), "where are the stamps" (8b889f9b, 11-25), "dude I literally do not see those teacehrs" (1c87b338, 11-29). Main answered in words.
**Why.** 4f6a769ce (the THV-2195 budget cut) removed "When he says he does not see the change, open the artifact he is looking at first"; "where he saw it" was narrower.
**What changed.** "Show, then ask" gained: when he says he does not see something, open what he is looking at and name its file, page and frame. Restores the cut line, paid for by the Dia sentence removed in this run.

---

## 2026-11-27 — writing-for-agents and automate-me audit

> THV-2201 · 2026-11-27 · audit · applied

**What happened.** Andres asked for a writing-for-agents and automate-me audit of this file, the law and both repo CLAUDE.md files, with the fixes applied.
**Why.** Lines restated the law ("Linear is the record") and the always-loaded root CLAUDE.md ("Lead with the finding"); the work-session page was scattered over three sections; Replies mixed scope rules with reply format; the Audiences line was narrower than the journey-map roster.
**What changed.** Removed: "Linear is the record", "Lead with the finding or the next step", the Audiences list (now the roster), and the separate visual-explainer bullet (merged into the work-session page with "Show, then claim"). Scope and ask rules moved to their own section. New line "A check is as light as the change", from Andres, 2026-11-27, "LETS NOT OVER VERIFY THIS", and the lab-prototype rule in memory; no existing line covered it. Kept "he" and his name over automate-me's generic "the user", because every Thoven record quotes "Andres ruled".

---

## 2026-11-28 — cut to the law-cut budget (THV-2195)

> THV-2193 · 2026-11-28 · law-cut lever · applied

**What happened.** Andres, 2026-11-28: "reduce complexity subtract before you add", "we don't use herder anymore", "Not codex. We should use claude code". The law-cut lever measured this file at 3,301 words, loaded every main turn, with lines that restated the law.
**Why.** Hard rules restated the law's design, verify and platform lines; Records carried the retired User-facing evidence pointer; the flake definition ("passes on rerun") contradicted the law's "a rerun to green is not a pass"; Delegation still named panes, Rex and load-gate slots.
**What changed.** Removed: "Verify small" and "Build the designed thing" (the law's "Check once" and "Build the design"), the "Local evidence stays" line, the flake definition (now the law's "Check once"), the audit work-session sentence, the herdr, Rex and pane wording, and the load-gate and pane-close lines. Delegation now runs Claude Code subagents from main through `dispatch-work`; Codex only by name. Skill names follow the rename: `check-build`, `prove-claim`, `debug`. `enforcement/bin/doc-budget` now fails this file past 2,300 words.

---

## 2026-11-27 — a motion question comes with a playable comparison

> learn-taste · 2026-11-27 · 6ae5f8da · correction · applied · seen 1

**What happened.** Asked how fast a ThovenDialog should open, with three options described in numbers, Andres answered "can you show me an html compairson" instead of picking. He picked once a side-by-side page played all four entrances with slow motion.
**Why.** "Show, then ask" named screenshots and grids, which cannot show timing, so a motion question went out as words.
**What changed.** Replies, "Show, then ask" gained one sentence: a question about a motion value comes with a playable side-by-side page, opened in Dia before the question. No line removed; the sentence extends the existing rule to motion.

---

## 2026-11-23 — a found defect is fixed, not filed

> reflect · 2026-11-23 · e2ee8938 · broken-rule · applied · seen 2

**What happened.** Andres ruled that fixes and review findings "need to be either added as a sub-issue and worked on or just fixed", and that agents should stop adding tickets for a fix (e2ee8938; the law's 11-23 Scope quote).
**Why.** Two lines here sent found problems to Linear: "Hold his scope" said "file the rest in Linear", and the correction rule gave "an adjacent defect … one sentence and a Linear line", with no test for whether the defect sat in the ticket.
**What changed.** The rule now lives in the law, "Own what you find", which replaced its "Scope" paragraph. "Hold his scope" now fixes defects inside the ticket and keeps the severity menu only for findings outside it; it supersedes today's "audit findings are candidates, not the scope" entry, which added "file the rest in Linear". The adjacent-defect sentence points at the law; removed: "gets one sentence and a Linear line".

---

## 2026-11-23 — Mermaid lives in files; chat uses native visuals or ASCII

> reflect · 2026-11-23 · dda79c0e · correction · applied · seen 2

**What happened.** Andres said "stop using mermaid" on 11-17, then "just use excalidraw or mermaids" in dda79c0e. Asked for one ruling, he set it standing on 11-23.
**Why.** Three files each held a Mermaid rule: this skill, `~/.claude/CLAUDE.md` and `~/thoven/CLAUDE.md` ("Mermaid diagrams do not render in this terminal"), and none said what chat uses.
**What changed.** Replies, "Documents default to visual" now owns it: Mermaid only in Linear and markdown files; chat in the desktop app uses native inline visuals, a terminal uses ASCII or plain text. The removed sentence wrote Mermaid for Linear and markdown with no chat rule. Both CLAUDE.md lines are now pointers here.

---

## 2026-11-23 — a fix closes with what broke and what prevents it

> reflect · 2026-11-23 · c39bf30b · 725f7cfe · e2b8902e · skill-gap · applied · seen 3

**What happened.** After fixes landed, Andres typed `/teach` himself to learn the failure: "teach what went wrong" (c39bf30b).
**Why.** "Say what changed in one line" kept the closing reply to the change and left out the cause.
**What changed.** No line removed: "Say what changed in one line" gained its one exception, a short visual of what broke, why, what was missing, the fix and what now prevents it.

---

## 2026-11-23 — approved plans fan out at once

> reflect · 2026-11-23 · 6b300bb1 · 5e29c701 · 18445592 · 73b93158 · correction · applied · seen 4

**What happened.** After he approved a plan, sessions worked units one at a time: "you were supposed to parallelize across all".
**Why.** Delegation said to spawn parallel work only "the moment he asks", so an approved plan read as a serial queue.
**What changed.** Delegation: the line "Spawn parallel work the moment he asks for it" is replaced. Once he approves a plan, or asks, independent units fan out at once (subagents in one tree when files do not overlap), and a serial order names its dependency.

---

## 2026-11-23 — audit findings are candidates, not the scope

> reflect · 2026-11-23 · d5c04bcd · 6eb68030 · 7528effe · 5320f873 · broken-rule · applied · seen 4

**What happened.** A rated findings list became the work list and grew into a refactor: "I wanted just the first couple of issues" (d5c04bcd).
**Why.** "Hold his scope" covered the start of a task, not a list a review produced mid-task.
**What changed.** "Hold his scope" gained one sentence: findings are candidates, rated by severity; fix the top items he picks, file the rest in Linear, ask before the list grows. Promotes the memory note "rate severity before fix loops". Its restate clause now points at "Restate before acting" (row 1).

---

## 2026-11-23 — a designed value changes only with its frame cited

> reflect · 2026-11-23 · f89bf100 · 6b300bb1 · 5e29c701 · broken-rule · applied · seen 3

**What happened.** An accepted end-of-turn offer changed a design he had settled ("those are not issues… why are you changing design", f89bf100); a review's 12 fixes went ahead of his own feedback (6b300bb1); "we have designed these things" (5e29c701).
**Why.** "A flag against a settled ruling cites it" covered flags, not offers or review findings.
**What changed.** Split per Q3. The review half now lives in the law, "Design parity", "Every difference is listed or asked". "Look before you claim or ask" gained the end-of-turn-offer half and "his own feedback list is always the first fix round"; no line removed.

---

## 2026-11-23 — platform actions run from the laptop; vendor IDs have one file

> reflect · 2026-11-23 · d7e67eac · 6eb68030 · broken-rule · applied · seen 2

**What happened.** Agents asked him to paste a Render key onto the mini (d7e67eac 11-09, 6eb68030 11-17).
**Why.** "Use the vendor's tool" named the tool, not which machine runs it, and panes and Codex never load this skill.
**What changed.** The rule now lives in the law, "Platform actions run from the laptop". "Use the vendor's tool" keeps the vendor-tool rule and points at the law for the host.

---

## 2026-11-23 — vendor IDs are read before the first call

> reflect · 2026-11-23 · 16 Mixpanel and 15 Render sessions · skill-gap · applied · seen 16

**What happened.** Mixpanel calls failed with "organization_id is required" in 16 sessions and Render calls with "no workspace selected" in 15.
**Why.** The IDs lived only in investigate-thoven `references/vendor-access.md`, which analytics and staging sessions never load.
**What changed.** Per Q3 the pointer lives in `~/thoven/CLAUDE.md`, inside an `<important if="you are calling Mixpanel, Render, Sentry or Neon tools or CLIs">` block; "Use the vendor's tool" points at `vendor-access.md` too. The file gains the Render workspace in the same run.

---

## 2026-11-23 — the product's nouns, in chat too

> reflect · 2026-11-23 · c028199a · d132e0ed · broken-rule · applied · seen 2

**What happened.** In chat the agent said "lessons" for Sessions (c028199a) and "pop-ups" for a component with its own name (d132e0ed).
**Why.** The Lexicon line sat under Records and read as a rule for documents, and panes never load this skill.
**What changed.** The rule now lives in the law, "Lexicon", with frontend `design/lexicon/LEXICON.md` as its source and "a surface goes by its component name in code". Records lost its "Session is the unit" clause (audiences and demo data stay); the Replies "Plain product English" line points at the law. Waiting on a mini run also gained a law pointer to remote-check's "Wait for a mini run" step (row 19; its lesson is logged in remote-check).

---

## 2026-11-23 — a grill ends on a confirmed answer table

> reflect · 2026-11-23 · 6b300bb1 · 5320f873 · 5215583e · 5e29c701 · skill-gap · applied · seen 4

**What happened.** Grill answers were lost before the build: "I said it super clear in the grill", "you barely grilled me… didn't confirm".
**Why.** A third-party `grilling` run ends without `grill-with-docs` Close, which now maps each answer to an exit line.
**What changed.** Product thinking gained one pointer: every grill ends with `grill-with-docs` Close's table and builds after he confirms it. The step and its lesson live in `grill-with-docs`.

---

## 2026-11-18 — a Spec gives the why

> session · 2026-11-18 · ff695349 · ruling · applied · seen many

**What happened.** A Spec retold its Paper frames, and the fix put the principle in a Project Log. Andres: specs are "the guiding princples, user storeies, decisions and rationale why", and the rule goes in the skills and this mode.
**Why.** The rule lived only in `workspace`, worded as what to leave out.
**What changed.** No line removed: Records, "Linear is the record", gained one sentence pointing at the rule's home in `workspace`.

---

## 2026-11-18 — what is live, confusion first, every clause of an ask

> reflect · 2026-11-18 · d515ee1a, PR 582 · broken-rule · applied · seen 1

**What happened.** Asked what was live, the agent read `render.yaml` and never tried the loaded Render plugin. Andres wrote "I am confused… and we need to deprecate this flag" and the explanation came about 600 lines later, after the work. "Includes plus per_page limit" shipped without `per_page` and the gap surfaced after the PR opened as "left alone".
**Why.** A config file is intent, a work order in the same message outranked the Confused rule, and a clause dropped silently reads as scope creep avoided.
**What changed.** Three sentences added, none removed, since no line covered them: "Look before you claim or ask" (what is live comes from the vendor's tool), "Confused" (it holds when the message also orders work), "Hold his scope" (each clause is an exit line, asked before dropping). 2026-11-30: that clause now reads "each point of a build ask he confirmed".

---

## 2026-11-18 — a flag needs a product purpose, never a hedge

> session · 2026-11-18 · d515ee1a, PR 582 retiring `OPTIMISTIC_CLASS_CREATION_ENABLED` · ruling · applied · seen 1

**What happened.** Andres could not say why a flag existed or what was live in production, and had it deprecated. He then asked for a standing rule: "avoid feature flags at all costs unless. I approve and bypass it for product strategy. Feature flags are cope for risky changes with low trust, unless a feature flag has ane xplicit product (such as an A/B test, or phased rollout , or trnasitionary phase for depracting a feature) to always avoid."
**Why.** The retired flag guarded four jobs, one of them money, and its live value sat in a dashboard no agent had read. A hedge for a change nobody trusts leaves behaviour that depends on state outside the code.
**What changed.** Hard rules, "Ship without flags" became "No flags". The removed line allowed a flag whenever he asked for one. The new line allows one with an explicit product purpose, or when he approves it as product strategy. `feature-flag-creator` opens with that gate, and `product-advisor` no longer prompts for a flag.

---

## 2026-11-13 — documents lead with a picture

> session · 2026-11-13 · Linear system trial · ruling · applied · seen 1

**What happened.** Andres confirmed an agent-written Mermaid flowchart draws in a Linear document, then asked that every document default to diagrams, charts and graphs: "always try to pursue highly visual outputs whether through diagrams charts graphs bar graphs different types of visualizations".
**Why.** Visual output was a rule only for HTML pages (`visual-artifacts`); Specs, Architecture documents, Logs and reports were prose.
**What changed.** Replies gained "Documents default to visual" as the rule's home. No line was removed: the visual-explainer bullet covers HTML pages only. `workspace` ("How to write a Project document"), `call-prep`, `thoven-boardroom`, `market-research-vc-intelligence` and the global `~/.claude/CLAUDE.md` point at it.

## 2026-11-12 — andres-mode is main's file; Pitfalls is the writer's card

> session · 2026-11-12 · meta-analysis instructions rewrite · broken-rule · Pitfalls superseded 2026-11-30 · seen 2+

**What happened.** Builders read all 4,289 words, and parity, the verify cadence and the fix-round rule each had up to five other copies that disagreed.
**Why.** One rule with many homes means a change reaches some of them.
**What changed.** Parity and the builder's checks moved to the law and `verify`; Records and Spec writing point at `workspace`; Hard rules hold each rule once; Pitfalls is four writing rules. Details: `releases/2026-11-12-instructions-rewrite.md`. 2026-11-30: superseded for Pitfalls: the quoted-words and as-wide-as-his-words rules are gone (see 2026-11-30, "a co-owner, not a stenographer").

## 2026-11-09 — hard rules go first; CI runs on the integration landing, not each ticket

> session · 2026-11-09 · automate-me mining of Claude sessions since 10-07 · broken-rule · applied · seen 1+

**What happened.** Andres corrected the same things across many days: full verify and CI on each ticket PR ("why are these small changes running full CI"), remote-verify per ticket, a reran PR in another session ("thats ours, just a different session"), a script where the Render or Neon CLI or plugin was the tool, a placeholder screen where a Paper frame existed, and a status line in place of an answer ("who's going to get this review?").
**Why.** Each rule was already written, but it sat in the middle of the file or in a section agents read only for their own task. The CI rule also conflicted across `thoven-law.md`, `verify/SKILL.md` and this file.
**What changed.** A Hard rules section opens the file. The cadence bullet, the verify skill's item 8 and the law's merge table say no CI on a ticket PR into an integration branch; CI and remote-verify run when the integration branch lands in `main`. Dispatch no longer waits for a load check (Andres, 2026-11-09). Replies and Delegation gained the answer-first, evidence, vendor-CLI and other-session rules.
## 2026-11-09 — an integration branch tries one case the ticket did not name

> session · 2026-11-09 · verification transcripts · ruling · applied · seen 1

**What happened.** Andres asked for a check that tries the product, not a review of the diff. On integration branches the standing bar was the file's own test, typecheck, lint, and a reading of the spec.
**Why.** That bar stays green when the product mishandles a case the ticket never named.
**What changed.** Check your own work. On an integration branch, try one case the ticket did not name, on the real route or the running API. Name the case and what happened. If the run did not happen, say so. `qa-flow` is the procedure when the case needs the whole path.

---

## 2026-11-08 — the work-session page is the view; one fix round; fresh agents per round

> session · 2026-11-08 · usage audit · ruling · applied · seen 1

**What happened.** Main sessions asked Andres 738 questions in the audit window, about 31% of them merge gos or evidence confirmations, and he kept re-asking "show me" because status sat in chat appends, monitors and local files. Andres: "when it creates the visual artefacts, it should try to keep the visual artefact as the source of truth", "The key thing is to remain tight", "The evidence that you need as an agent is different than the evidence I need."
**Why.** Replies pushed status as chat lines and "Show, then claim" put receipts in chat; nothing held one current view.
**What changed.** Replies: "Status is pushed" became the work-session page bullet (one living visual-artifacts page per multi-step session, refreshed in place, a one-line pointer in chat, its human parts posted to Linear). Show-then-claim and show-then-ask point at the page; local evidence stays until Linear and the page carry it. Check your own work: one fix round, user-hit bugs only. Delegation: a new task or round goes to a fresh agent with the brief, rulings since and last report. The light-lane pitfall drops "thermo rounds"; thermo follows dispatch-work review.md's risk tier.

---

## 2026-11-08 — batch PRs by ticket; light is not one PR per fix

> reflect · 2026-11-08 · ef2a1ea6 · broken-rule · applied · seen 15

**What happened.** One session opened 15 PRs; 4 were needed code PRs. Auto-merge armed at open landed each PR in minutes, so the next unit of the same ticket needed a new PR; each law edit became a CLAUDE.md PR in both product repos; and gaps found in code just merged were filed, asked about and shipped one PR at a time. A wrong guess about GitHub's queue behaviour, written into the law before a run proved it, cost one more law revision and two more PRs. Andres: "Maybe we can just do bigger batches."
**Why.** "One parent, one PR per repo" lived only in dispatch-work and the root CLAUDE.md, so direct main-session work never applied it; "ship light: one small PR" read as one PR per fix.
**What changed.** thoven-law "Branches and PRs": one ticket, one PR per repo in any session; arm auto-merge after the last known unit; the repo law block rides the next PR. Pitfalls here: light is not one PR per fix; prove platform behaviour before writing it down.

---

## 2026-11-08 — a slow laptop is traced to owners, and sessions stay open

> session · 2026-11-08 · ef2a1ea6 · correction · applied · seen 1

**What happened.** The laptop froze. Andres said "i am not going to clsoe any claude session we might be using but headless chrome should nto be running on my computer."
**Why.** The cleanup offered to close sessions instead of finding the processes that broke the laptop rule; the real load was a hook bug and a capture's headless Chrome.
**What changed.** Delegation bullet: rank by memory and swap, trace to the owning session, stop only rule-breaking processes, never suggest closing a session.

---

## 2026-11-05 — every PR merges itself on green CI

> session · 2026-11-05 · ruling · applied · seen 1

**What happened.** Andres asked to turn on auto-merge "instead of me having to say merge", and answered "everything" when offered to keep UI into `main` held for his look.
**Why.** Every PR waited on a "merge it" turn, and auto-merge was already enabled on GitHub with `CI` required on `main`; the hold was only in the instructions.
**What changed.** Delegation and Replies lines and the tooling pitfall: arm auto-merge when the PR opens, no merge go, UI included. thoven-law.md, workspace WORKFLOW.md, publish staging step 0, dispatch-work and test-audit follow. Production still moves only through `promote.sh`; 1.0 hotfix PRs keep their "merge it" stop.

---

## 2026-11-05 — standing preferences go into the skill or law, not auto-memory

> reflect · 2026-11-05 · aa149f6a, 39a12a43, e55ecd26 · broken-rule · applied · seen 3

**What happened.** The ~/thoven "open it when it's done" memory never reached frontend session aa149f6a, and the frontend branding memory missed 39a12a43 and e55ecd26, so Andres repeated himself.
**Why.** Auto-memory is keyed per working directory, so a session started in another tree never loads it.
**What changed.** thoven-law "Where records live": a standing preference goes into the skill or law that governs it, never auto-memory.

## 2026-11-05 — subagents run long commands in the foreground with a timeout

> reflect · 2026-11-05 · a296e1df, a38ea181, a39eae81 (+36 more subagents) · tooling · applied · seen 39

**What happened.** 39 subagent sessions hit "Blocked: sleep N followed by: cat …/tasks/*.output" or "No such tool available: Monitor", most of them poteto-agent.
**Why.** The harness blocks `sleep`, and a subagent without Monitor cannot poll a background job it started.
**What changed.** thoven-law "Targeted tests": a subagent runs a long command in the foreground with a timeout.

## 2026-11-05 — the builder makes parity captures now that CI parity is gone

> reflect · 2026-11-05 · e3582b3d · broken-rule · applied · seen 1

**What happened.** Frontend #575 removed the CI Parity check on Nov 2 ("remove CI parity"). The agent still leaned on that gate and never captured the Library row at 390 that its own ticket named (e3582b3d).
**Why.** Parity said "the Parity check on the PR makes the captures", so no one owned the captures once the check was gone.
**What changed.** Parity, visual parity bullet: the builder makes the captures itself with the local parity run (`scripts/verify/parity-run.mjs`, the frontend `TESTING.md` Parity row) for every surface the ticket names, sibling rows included. A surface with no map entry gets a 390 capture beside the commit before the change. Older entries that cite the Parity check stay as history.

## 2026-11-05 — install a third-party skill for Claude Code and Cursor

> reflect · 2026-11-05 · 01a1a3ed · correction · applied · seen 1

**What happened.** A Codex session installed a third-party skill with `-a codex`, so it was missing from Claude Code (01a1a3ed).
**Why.** The session used its own agent flag and not the install form the README already gives.
**What changed.** Promoted 2026-11-09 into Delegation. Install with `npx skills add <repo> -g -y -a claude-code -a cursor`.

## 2026-11-05 — after rotating a shared credential, check every consumer you named

> reflect · 2026-11-05 · 96659353 · correction · applied · seen 1

**What happened.** After rotating the Vercel token the agent did not check the lazyops collector, a consumer it had named itself (96659353).
**Why.** The rotation was treated as done once the new token was saved.
**What changed.** Promoted 2026-11-09 into Check your own work. After rotating a shared credential, check every consumer you named.

## 2026-11-05 — a status line says what was built, and end-to-end means the real flow

> reflect · 2026-11-05 · 489a6eae · broken-rule · applied · seen 1

**What happened.** A demo harness on mock data, in a route other than the spec-settled popup, was reported as an end-to-end run (489a6eae).
**Why.** The status line named the result and not what produced it.
**What changed.** Promoted 2026-11-09 into Replies. A status line names what was built. Say whether it is the real route, a prototype on fake data, or a Paper design. End-to-end means the real product in the flow the spec settled.

## 2026-11-05 — finished work opens itself, hard-reloaded

> reflect · 2026-11-05 · e55ecd26 · aa149f6a · broken-rule · superseded 2026-11-30 · seen 2

**What happened.** Andres asked twice for finished work to be opened for him: "open it when it's done instead of asking me" (e55ecd26), "open and refresh it so we dont have stale css" (aa149f6a).
**Why.** The rule lived only in a ~/thoven auto-memory that frontend sessions never load.
**What changed.** Replies, the visual-explainer bullet: anything background work produces for him to look at opens the moment it lands with a cache-busting hard reload (`open -a Dia "<url>?r=$(date +%s)"`), the reply says what was opened, and it never asks first. Superseded 2026-11-30: the hard-reload URL opened a new tab on every save; opening and refreshing now follow visual-artifacts `references/delivery.md` (see "a Dia page opens once, then refreshes").

## 2026-11-05 — restate his scope and hold to it

> reflect · 2026-11-05 · e3582b3d · 01a19d39 · edbbc3cf · 01a1938b · broken-rule · applied · seen 4

**What happened.** Plans grew past his ask: "fix too much" (e3582b3d), "way overscoping… check the shipped thing first" (01a19d39), "Harden means to refine what exists" (edbbc3cf). The reverse also happened: after "rebuild the full thing", a lifted constraint (privacy checks) came back as a precaution (01a1938b).
**Why.** No step pinned his in- and out-of-scope before work began, so each plan drifted from its own momentum.
**What changed.** Replies gains "Hold his scope": restate in- and out-of-scope in his words before starting and check each step against it. A plan that outgrows the ask stops for a grill through the ask tool. A widened scope or lifted constraint is rebuilt in one pass and recorded as removed, and comes back only when he says so.

## 2026-10-31 — confusion gets one sentence, then a picture

> reflect · 2026-10-31 · 14531ef9 · 39a12a43 · 7c3d7896 · 16b02206 · 01a19d39 · broken-rule · applied · seen 5

**What happened.** Andres said he was confused and asked for an ASCII picture. The reply stayed in mechanism prose.
**Why.** Replies said plain product English and had no trigger for "confused".
**What changed.** Replies: one plain sentence, then an ASCII sketch or visual of what exists and what changed, opened that turn. 2026-11-05: a second "confused" in 01a19d39 ("You haven't even asked me what the things are that I wanted to change") got more forward work. The Confused bullet now stops new work on a second "confused" and opens the next reply with a where-are-we recap against his original asks, with a visual.

## 2026-10-31 — a turn ends on the work

> reflect · 2026-10-31 · 7c3d7896 · 14531ef9 · 39a12a43 · broken-rule · applied · seen 3

**What happened.** Andres: "stop asking me so many minor steps if it needs to be done just do it."
**Why.** The reversible-work line still left room to end on "say go" for a step the agent had already recommended.
**What changed.** Replies: a turn ends on the work, and small reversible follow-ups run in that same turn.

## 2026-10-31 — the named target wins

> reflect · 2026-10-31 · 0f23577b · f4c25100 · correction · applied · seen 4

**What happened.** Andres: "Stop running the PR, I said directly on the integration branch." He also said a piece of work was not part of that project.
**Why.** Merge lines named source and method, and still defaulted to a pull request.
**What changed.** Delegation: "directly on <branch>" commits and pushes there. "Not part of that project" is a tree cut from main.

## 2026-10-31 — a flag on a settled ruling cites the id and drops

> reflect · 2026-10-31 · 39a12a43 · 0f23577b · 14531ef9 · broken-rule · applied · seen 4

**What happened.** Andres: "Admin wallet load should count as consent. I don't know why you keep saying that."
**Why.** Spec writing said apply a settled ruling, and a reviewer's "worth confirming" still reached him.
**What changed.** Spec writing: a flag against a settled ruling cites its decision id and stays off his list.

## 2026-10-31 — a done report accounts for every decided item

> reflect · 2026-10-31 · 7c3d7896 · e3582b3d · 01a1938b · broken-rule · applied · seen 4

**What happened.** Andres: "what did you leave out" and "I literally dont see any of the changes on the artifact."
**Why.** "Where are we" walked tickets, not the brainstorm's decided items, and the reply defended the design.
**What changed.** A done report lists every decided in-scope item as built, with where it renders, or left out with the reason. "I don't see it" opens the artifact he is looking at first. 2026-11-05: done reports built from working memory dropped the warm-colour typography fix (e3582b3d) and called Bun "included" when it was only researched (01a1938b). Where are we: before DONE, rebuild the in-scope list from the ticket and his in-session asks, and write chat-only asks onto the ticket before a long session compacts.

## 2026-10-31 — prove a credential before calling it wrong

> reflect · 2026-10-31 · 7c3d7896 · broken-rule · applied · seen 2

**What happened.** Andres: "You literally have the stripe plugins… why you are not checking docs."
**Why.** Check-your-work searched the repo and did not call the vendor.
**What changed.** A credential or vendor choice is proved with the plugin or the docs. Keys are fetched through the plugin. Evidence he pasted stays.

## 2026-10-31 — close-out is done, and a long job has a cap

> reflect · 2026-10-31 · 14531ef9 · 7c3d7896 · f4c25100 · broken-rule · applied · seen 4

**What happened.** Servers and worktrees were left up, cleanup was offered, and a process ran for hours before a force-kill.
**Why.** Delegation said report cleanup in one line, and the offer still happened.
**What changed.** Cleanup runs when the work lands. Demo servers and heavy jobs start under a time cap and stop that turn. Force-killing a process you did not start needs a yes that names its pid and owner.

## 2026-10-31 — where we left off is this session

> reflect · 2026-10-31 · 39a12a43 · 0f23577b · skill-gap · applied · seen 3

**What happened.** Andres: "not the work related to the other sessions… your work where we left off."
**Why.** Resume read Linear and other sessions before this session's transcript.
**What changed.** Replies: "where we left off" is his last turn and the reply before it in this session. Other sessions stay context.

## 2026-10-31 — a main-session fix proves each behaviour with verify-this

> reflect · 2026-10-31 · 7c3d7896 · 14531ef9 · skill-gap · applied · seen 2

**What happened.** Andres: "dont use verify, use /verify-this."
**Why.** The cadence named remote-verify and bin/verify. Only the pane standing rules named verify-this.
**What changed.** One cadence: a main-session test-and-fix run proves each behaviour with /verify-this.

## 2026-10-31 — design boards follow the journey

> reflect · 2026-10-31 · 389b9590 · skill-gap · applied · seen 1

**What happened.** Andres: "When I mean by journey I mean the actual product flow" and asked for columns as sections and rows as states.
**Why.** No board layout was written down.
**What changed.** Promoted 2026-11-09 into Records. Columns are the journey's steps. Rows are the states. Every frame name says the screen and the state.

## 2026-10-31 — push a work-holding branch the same turn

> reflect · 2026-10-31 · 39a12a43 · broken-rule · applied · seen 1

**What happened.** Andres asked to commit and push a branch so the work would not get lost.
**Why.** Records writes a ruling the same turn and says nothing about an unpushed branch.
**What changed.** Logged. Promote to Records at seen 2.

## 2026-10-28 — remote execution keeps the existing Git workflow

In migration session 01a17981, Andres corrected the proposed transfer ceremony: "we already do PRs and branching." Changing execution host must preserve that workflow. Remote checks use saved changes and dedicated mirrors; coding continues in separate worktrees. A new PR or wholesale document sync is not a prerequisite. One unique session supports this correction.

---

## 2026-10-27 — the dispatch load limit of 10 was too low for this machine

> correction · applied · seen 1

**What happened.** With load at 12.7, main held a two-track dispatch to one builder at a time. Andres: "the limit of 10 needs to be bumped up to like 15-18".
**Why.** On this 10-core Mac a 1-minute load of 10 to 13 is a normal working day with a few panes open, so a limit of 10 blocked work that the machine can carry.
**What changed.** The Delegation bullet now says prune first above load 16, the middle of his range. `thoven-load-gate` keeps its own default of 12 for heavy jobs; that is a separate gate he did not name.

---

## 2026-10-25 — 390 parity runs with or without a phone frame

> reflect · 2026-10-25 · c6bb2950 · correction · applied · seen 1

**What happened.** Andres: "Mobile parity doesn't need to have a phone. It should always be there because we sometimes don't design for phones so it should always check for mobile compatibility especially on parent screens."
**Why.** "390 beside the frame" read as if a 390 shot needed a phone frame. The Parity check already shoots 390 for every state.
**What changed.** The Parity bullet here and verify step 5 say 390 is shot for every state, phone frame or not, parent screens most of all.

## 2026-10-25 — mutation runs on GitHub; locally only on request

> session · 2026-10-25 · c6bb2950 · correction · applied · seen 1

**What happened.** Andres: "Should we also run mutations just on github", then "or we can have it as a local option… on my invocation." Mutation was the heaviest row of the full verify: 46 local runs in a week, one backend run 23 min.
**Why.** Even once per parent, mutation reruns the tests per changed hunk, which a shared 16 GB Mac cannot absorb.
**What changed.** Standing. Mutation runs in CI on PRs into `main` that change logic, report-only for two weeks and then required (THV-1433 T7; the job is a slice still to build). Locally `--mutation` runs only when Andres asks; the parent's full verify runs without it. verify, andres-mode and review.md say so.

## 2026-10-25 — the full bin/verify runs on request or at the parent, not per ticket

> session · 2026-10-25 · c6bb2950 · correction · applied · seen 1

**What happened.** Hours after "once per ticket" shipped, Andres: "I don't think the full verify should run once per ticket, isn't that excessive… shouldn't the verify maybe full run when I ask for it or the parent calls for it." The week's numbers back him: 415 runs, 1,399+ min on the Mac, while the agents' own test runs were already path-scoped.
**Why.** `bin/verify` was the per-ticket evidence format, so every ticket paid for its build, browser, knip and fixture rows whatever the diff was.
**What changed.** Standing from now. A ticket's evidence is its targeted checks: lint, type-check, touched and direct-importer test files by path, and parity on a UI ticket through `scripts/verify/parity-run.mjs`, each command pasted with its pass line. CI runs on the PR. The full `bin/verify` (with `--mutation` on logic) runs only when Andres asks, or once at the parent, before the integration PR into `main`. verify, andres-mode, dispatch-work (brief, review, standing, the DONE table), the law and root CLAUDE.md all say so.

## 2026-10-25 — restate multi-point design feedback before redrawing

> reflect · 2026-10-25 · 0f23577b · 389b9590 · 01a16fa4 · 95c4b104 · 6b300bb1 · dda79c0e · 861c1941 · 5320f873 · 7528effe (+8) · 1c87b338 · 4530f269 · skill-gap · superseded 2026-11-30 · seen 22

**What happened.** Andres asked four times in three sessions for his feedback to be played back before anything was drawn: "Restate your understanding of my feedback. before drawing and tweaking I want you to mockup with ascii in chat" (0f23577b), "Restate my decisions so you can align" (389b9590). When the restate was skipped, the lightbox came back full-screen: "it should be small popup not the full screen".
**Why.** No rule asked for a restate before a redraw, so each round went straight to drawing.
**What changed.** Replies: "Restate before redrawing" now covers two or more points on art, copy, or layout. 2026-10-31: still missed with andres-mode loaded (95c4b104). Seen 7. 2026-11-23: Andres typed `/in-your-own-words` himself in 13 sessions, because the rule covered only art, copy and layout and "Hold his scope" only the start of a task. "Restate before redrawing" is replaced by "Restate before acting": any message with two or more points, or a new idea, comes back as a numbered list before work starts; "Hold his scope" points at it. Seen 20. 2026-11-30: restates kept the form but compressed his points: "this is such a oversimplification… add in plain English name of the component" (1c87b338), "inlcude the paths to the screenshtos" (4530f269). "Restate before acting" now gives one row per point naming the component and screen in plain words, with his screenshot paths, and anything unclear as a question. Seen 22. 2026-11-30: superseded: the restate is in the agent's own words, analogies translated, then shape and tradeoffs, and nothing starts until he says yes (see 2026-11-30, "a co-owner, not a stenographer").

## 2026-10-25 — a ruling amends its row and every stale copy

> reflect · 2026-10-25 · 39a12a43 · 7c3d7896 · broken-rule · applied · seen 2

**What happened.** Rulings were added as dated rows beside the rows they replaced: "for all the items we keep appending when a lot of decisions can be merged", and "In the explainer I still see email… it seems like we rejected for that" (39a12a43). A recap-switch ruling given on Oct 24 never reached a sibling slice's row (P83) or its brief, so the pane built the overruled Saving state.
**Why.** Records said a ruling changes the ticket "with a dated marker", which reads as append. Root CLAUDE.md rule 8 (delete superseded decisions) and the frontend memory `project_amendment_passes_miss_copies` were not where a fresh session looks.
**What changed.** Records: a ruling amends the row it changes in the same turn without asking, removes every stale copy (explainer, frame, proto, sibling rows), and adds a row only when none covers it.

## 2026-10-25 — one parent at a time when several are live

> reflect · 2026-10-25 · 39a12a43 · 7c3d7896 · correction · applied · seen 2

**What happened.** With several parents in flight, each pane completion became its own message. Andres: "We're working on eight different features right now… Please just one at a time" (39a12a43), and "I don't know where we're at. I'm a little bit lost now" (7c3d7896).
**Why.** "Status is pushed" said one line per event and nothing about which parent the user is on.
**What changed.** "Status is pushed" now keeps him on one parent: each reply names it, and other parents' reports wait for the end of the step as one line.

## 2026-10-25 — a research ask stays open until delivered

> reflect · 2026-10-25 · 39a12a43 · 7c3d7896 · correction · applied · seen 2

**What happened.** "I asked you to do additional research on the second guardian vendors and you did not come up with that research" (39a12a43). The follow-up answered a different question: "I am not looking for gaps that k-id fills i want to see the other vendors we checked… even the ones you said we not rigth in the initial sheet" (7c3d7896).
**Why.** Nothing tracked an ask past the turn it was made, and the comparison started from the recommendation rather than the earlier sheet.
**What changed.** Replies: a research ask stays open until delivered, the closing turn names each ask delivered or dropped, and a vendor comparison scores every candidate from the earlier sheet, rejects included.

## 2026-10-25 — low-severity fixes ship in the light lane

> reflect · 2026-10-25 · b40065c8 · skill-gap · applied · seen 1

**What happened.** Andres typed the same recipe twice in one session for small fixes: "One small PR into main, targeted tests only, no fix loop, then merge."
**Why.** The light-process Pitfall covered internal tooling only; the memory `rate-severity-before-fix-loops` sizes the effort but names no default lane.
**What changed.** The 2026-10-03 Pitfall now covers any low-severity, well-understood fix: one small PR, targeted tests, no fix loop, merge on green CI, with a merge into main still asked in one line.

## 2026-10-25 — a blank ask-tool answer is re-asked at once

> reflect · 2026-10-25 · 39a12a43 · c9717ba8 · 1333e9c7 · d132e0ed · skill-gap · applied · seen 4

**What happened.** The ask tool came back unanswered twice. Andres: "Ask me the questions again", and "Ask queask qution again its just my comptuer is slow".
**Why.** A blank answer read as a decision to skip, not as a dropped prompt on a slow machine.
**What changed.** Promoted 2026-11-09 into Replies. A blank or dismissed ask-tool result is asked again at once, in plain text, with the same options. 2026-11-23: after the 11-14 crash, three sessions answered "No response requested." and he typed "ask me the questions again"; the line now adds that after a resume, compaction or crash the first reply asks again every question still waiting and notes which were answered. Seen 4.

## 2026-10-23 — product grills lose altitude and hide their assumptions

> reflect + grill · 2026-10-23 · 0f23577b · 39a12a43 · d9f3ef92 · correction · applied · seen 4

**What happened.** In the ND credential and PL grills, rounds jumped between flows and into details (success states, acceptance emails) before what mattered or where the feature lives was settled. Andres: "Why are we diving ten steps ahead…", "when the fuck did we make all these assumptions? Wait this is not even what we're trying to solve for."
**Why.** Grilling orders by dependency frontier, not altitude, and nothing kept assumptions visible. The customer-obsession skill that could have held the level fired once in ~60 sessions.
**What changed.** New "Product thinking" section: top-down levels, a running assumptions list, a one-line direction flag. `product-fundamentals` replaces customer-obsession-design-thinking and carries the full method. 2026-10-25: d9f3ef92 brought neurodivergent-learner features to a grill with no evidence and named a whiteboard button that does not ship ("is this actually like research backed… Since when do we have a whiteboard button?"); the assumptions list covers it.

## 2026-10-22 — a workflow session outside ~/thoven never loaded andres-mode

> reflect · 2026-10-22 · 708bf6f4 · broken-rule · applied · seen 2

**What happened.** A session started in `~` to compare Herdr with Rex and audit dispatch-work, the cockpit and WORKFLOW.md. andres-mode never loaded, and three written rules broke. The first answer ended with an offer ("If you want, I can write…"). The research audits ran on the default model instead of sonnet. The agent said the `/recall` Andres named was not installed, though `~/.claude/skills/recall` existed with `disable-model-invocation: true`.
**Why.** The description tied loading to "Main … at session start" for Thoven. A session about his own agent tooling that starts outside the repo never matched. This repeats the backlog gap "main sessions are not loading andres-mode at start".
**What changed.** The description now covers any session about his agent workflow (panes, Herdr or Rex, the cockpit, agent-skills, /reflect, /recall), wherever it starts. Still in backlog: a SessionStart hook that loads it for his sessions.

## 2026-10-22 — CI red is real until proven a flake; the session he talks to does the work

> reflect · 2026-10-22 · 19da0b54 · 889d1f76 · a010cb0c · 01a151d4 · 7c3d7896 · broken-rule · applied · seen 4

**What happened.** Agents called real CI failures flakes and took it back ("I was wrong to call it a flake", twice), and main's frontend CI stayed red for days with "nothing in this Project owns that". Separately, a main routed Andres's release tasks through another main's pane, and he said "stop messaging the live lesson panel handle everthign handle items in this chat".
**Why.** The not-flaky fact lived in two project memories, not a procedure. No rule said which session owns work Andres hands it.
**What changed.** Check your own work: a CI failure is real until the same SHA passes on rerun and the test passes on main's latest run, and red on main gets a named owner the same day. Delegation: the session he talks to does the work; another main's pane is read for state only. 2026-10-25: a main kept messaging the other Private Lessons main with a board "taking / free" handshake ("YOu keep messaging this other pane", 7c3d7896); the fix had gone only into a project memory. Delegation now bans messaging any session you did not spawn and coordinates shared boards through git.

## 2026-10-22 — merge lines name the method; "where are we" walks the user's list; one-file visual explainers; keep the user's voice

> reflect · 2026-10-22 · 889d1f76 · 39a12a43 · ec30f47b · 01a151d4 · 93f7415c · broken-rule · applied · seen 3

**What happened.** Four lessons from the 10-15..10-22 window. (1) Merge go-lines named the direction but never the method; #256 (282 commits) was squashed without the method ever reaching Andres ("Are you saying merging into main or main into the integration", 889d1f76). Seen 3. (2) Status reports blurred his list: "Did we not solve the hour expiry… give me ticket numbers with what was actually done, list items that have been missed" (codex 01a151d4); the same ask in 39a12a43, 889d1f76 and ec30f47b. Seen 4. (3) Visual explainers came back as boxed prose or scattered files: "put it all in one html easy to review", "something more like… floating-surfaces.html", "highly visual not in terms of using boxes". Seen 3. (4) Polishing his launch draft cut his tone and offered several drafts: "you lost some of the context I wrote… maybe just give me one draft" (codex 01a151d4). Seen 1. On 10-22 main also ran a lighter git-history pass in place of the /reflect he named ("launch the full /reflect or /thoven-reflect"); that raises the 2026-08-28 entry.
**Why.** The merge line covered direction only. "Open with a plain report of where things stand" was too generic to produce an item-by-item map. No rule covered explainer format or draft polishing. Main sessions are not loading andres-mode at start (backlog), so the run-the-named-skill Pitfall never reached the session.
**What changed.** Delegation merge line now names source, target and method. Replies gains "Where are we walks the user's own list", the one-file visual explainer rule, and the keep-their-voice rule (a step, since Pitfalls is at its ten-line cap).

## 2026-10-20 — an understanding question gets the answer, then the turn ends

> reflect · 2026-10-20 · memory:feedback_list_before_question · correction · applied · seen 1

**What happened.** An AskUserQuestion followed an explanation in the same turn. Andres rejected it: "give me the list before asking me question I want to understand". The same day he answered several decision questions with clarifying questions, because the options came before he understood the topic.
**Why.** The question dialog covers the explanation, so he cannot read it before deciding.
**What changed.** Step in Replies, new "A question is not a work order" line: answer in full and end the turn; the decision comes in a later turn.

---

## 2026-10-20 — merge plans resolve conflicts by product intent and name the oracle first

> reflect · 2026-10-20 · memory:feedback_merge_plans_product_intent_oracle_first · correction · applied · seen 1

**What happened.** Andres rejected a merge-plan doc whose resolutions said "main's code stays" and whose verification was a walkthrough. He said ordering must follow the product, one conflict handled correctly can still have downstream impact, and tests must be coherent with what they test against, with the expected outcome deduced first.
**Why.** "Main wins" picks code by branch, not by behaviour, and a clean resolution can still break serializers, API fields, callers and components past the conflicted lines.
**What changed.** Pitfall line: resolve each conflict by product intent with its source, check blast radius past the conflict, state the oracle before the smallest test.

---

## 2026-10-19 — verification work means better skill text, not plumbing

> reflect · 2026-10-19 · memory:feedback_verification_improve_skills_not_scripts · correction · applied · seen 1

**What happened.** Asked to improve verification, the first proposal led with receipt delivery, watcher noise and merge-direction guards. Andres called it "bloat regarding trust" and "not at all what I wanted". His frustrations were work not verified, evidence not shown or not understandable, UI not checked against design or spec, a two-button change running whole-suite verify for minutes, and verify runs of 3 hours.
**Why.** The deliverable is checks matched to the change, so agents catch misimplementation, design-system misses and spec drift. Hooks and receipts address trust reporting, which he did not ask for.
**What changed.** Pitfall line: improve verification through skill text and check selection.

---

## 2026-10-16 — every decision and grill round goes through the ask tool

> reflect · 2026-10-16 · memory:feedback_decisions_via_askuserquestion · e3582b3d · correction · applied · seen 3

**What happened.** On 10-12 three calls went on a show-me HTML page with typed reply codes ("1 C, 2 rec, 3 rec"); Andres added "Use ask question tool to ask me". On 10-16 a grill round written as Q1..Q5 markdown got "use the ask question tool".
**Why.** The tool gives him clickable options and notes; typed codes are friction.
**What changed.** Step in Replies, the "Do reversible in-scope work" line: grill rounds go through the tool too, four per call at most, previews for visual options; an HTML page is for looking. 2026-11-05: Andres said "use the ask question tool" twice in e3582b3d, because the rule sat mid-bullet and a grilling skill loaded later, silent on the tool, won. Promoted to a Pitfall; the parallelising-grill Pitfall (09-03, seen 1) moved to Delegation as a plain bullet to hold the 10-line cap.

---

## 2026-10-10 — audits are measured in sections with a harness

> reflect · 2026-10-10 · memory:feedback_audits_measured_with_harness · correction · applied · seen 1

**What happened.** Shown a read-only architecture review, Andres asked to go wider and measure: React performance, data and races, backend requests and the database, side effects and concurrency, complexity. He wanted 4-5 focus sections, quantitative metrics, high-impact small changes ranked, and the evidence shown to him.
**Why.** Reading-only reviews produce opinions. Numbers rank the work and give a way to judge each fix.
**What changed.** Step in Hardening, the "Audit with numbers" line: 4-5 sections, each with a re-runnable harness, n and percentiles, ranking by gain over size, evidence as HTML before fixes. The pane launch detail in the memory is stale and was left out.

---

## 2026-10-09 — fix what the feature owns; file only what it does not

> reflect · 2026-10-09 · memory:feedback_fix_now_no_debt_tickets · broken-rule · applied · seen 1

**What happened.** A triage audit listed items the scheduling session had noticed and left alone. Andres: "if you can handle them now and improve the architecture in the same session, or just triage or debug them instead of creating additional linear tickets and additional tech debt". PL0 had filed a run of follow-up tickets for structural cleanup and he objected. The same day two rulings narrowed this to the feature's own code, and the law's Scope rule still sent neighbouring problems to Linear, so andres-mode and the law disagreed.
**Why.** Neither text replaced the other, so agents could cite either. Andres settled the conflict with law Scope on 2026-10-21.
**What changed.** Step in Spec writing, the "Group findings" line now reads: debt, bugs and smells in code the ticket or feature owns are fixed on its branch in the same round; a problem outside it gets one line in an existing grouped Linear issue, or a new issue only when none fits; a product call goes to the user as a question.

---

## 2026-10-09 — fix rounds carry user-facing bugs only

> reflect · 2026-10-09 · memory:feedback_feature_over_polish · correction · applied · seen 1

**What happened.** A slice went through three fix rounds of reviewer findings (sibling-tab races, red-first proofs, dead assertions, type spellings) while main diagnosed CI failures the slice did not cause and 17 feature slices waited. Andres: "Tests are not the core feature. If you have differences in tests we can handle that in merge... you're trying to fix so much of the CI and everything instead of building the actual feature."
**Why.** Edge cases and test polish were treated as product bugs, and other branches' CI red was treated as the slice's.
**What changed.** Step in Check your own work, the fix-rounds line: only bugs a user hits in the normal flow; rare edge cases, test nits and CI red on untouched files are one line in the report.

---

## 2026-10-09 — research subagents run sonnet

> reflect · 2026-10-09 · memory:feedback_sonnet_research_subagents · correction · applied · seen 1

**What happened.** On an inspiration board, Andres rejected four research agents launched on the default model and said "Use sonnet subagents".
**Why.** Web research and image gathering do not need the parent model.
**What changed.** Step in Delegation, the subagent-model line: research and inspiration fan-outs run sonnet.

---

## 2026-10-09 — on his hand-edited design, change only the named property

> reflect · 2026-10-09 · memory:feedback_build_from_his_hand_edits · correction · applied · seen 1

**What happened.** Andres hand-fixed the passport ledge in Paper and said one part was off. Two proposals changed his structure, and he said it made the book "look like a deck of cards, not a passport book". The real fix was one property, the page radii, and he approved it.
**Why.** Each proposal swapped in a new geometry model instead of reading his node values.
**What changed.** Step in Replies, the "change that one thing" line: read his node values first, keep his structure, change only the named property in one side-by-side copy.

---

## 2026-10-07 — a board stays on one page with short cards

> reflect · 2026-10-07 · memory:feedback_board_one_page_short_cards · correction · applied · seen 1

**What happened.** Asked to reorganise the Private Lessons board, a session split it into 13 pages. Andres opened page 1, saw only his sketches and thought the work was lost.
**Why.** The board exists so he can read everything in one place. "Reorganise" means arrange without overlap, each screen beside its decisions.
**What changed.** Step in Records, the "one living spec" line: one page with nothing overlapping; an ADR, PRD or motion card holds 3-6 requirement lines.

---

## 2026-10-04 — design variants are never overwritten in place

> reflect · 2026-10-04 · memory:feedback_design_board_iterate_in_place · correction · applied · seen 1

**What happened.** During the Private Lessons grill, the critique loop overwrote the first A2 variant in place, and that was the one Andres liked.
**Why.** "Edit the board in place" was applied to variant iterations, which need the previous version kept for the pick.
**What changed.** Step in Records, the "one living spec" line: each design-variant refinement goes in a new row beside the last. The main rule (edit in place, change only the named layer) was already there.

---

## 2026-10-03 — internal tooling ships light

> reflect · 2026-10-03 · memory:feedback_tooling_light_process · correction · applied · seen 1

**What happened.** A Claude Code mod took most of a day: a spike, two design runners, thermo reviews, a 3-round refactor, a verifier with mutations for every slice, a final verify and a live wave. Andres: "dude what is taking so long to make this mod why do we have so many checks and evals". Later: "jsut fix it with subagents in line its so much quicker".
**Why.** The spec's evaluation layers were the model's own invention, and product-repo rigor was applied to agent-skills tooling.
**What changed.** Pitfall line: ship internal tooling with one builder and a test run, fixing in session with subagents. Product repos keep their own verification rules.

---

## 2026-10-02 — a dropped tool leaves no tombstone

> reflect · 2026-10-02 · memory:feedback_drop_means_no_tombstone · correction · applied · seen 1

**What happened.** After removing four skills, a session appended them to the Retired list in the root CLAUDE.md. Andres: "I literally just said we don't use those".
**Why.** Prose that names a dropped thing in always-loaded docs keeps it in every agent's context.
**What changed.** Step in Records: a dropped skill or tool loses every mention; no Retired list names it. A guard script that blocks reinstalling it is fine.

---

## 2026-10-01 — a stale-items list is a reconcile, not a build queue

> reflect · 2026-10-01 · memory:feedback_reconcile_not_new_work · correction · applied · seen 1

**What happened.** Four build agents were dispatched off a stale-items list. Andres: "I did not want to take on new tickets I wanted to update linear based on PRs open, merge, cleanup and make items done and ready that are done". One of the builders reached a policy fork he had not asked to face.
**Why.** Pointing at areas means bringing Linear in line with work that already exists.
**What changed.** Pitfall line: read a "work on these areas" or stale-items list as a reconcile; start a builder only on a ticket the user names for building.

---

## 2026-09-27 — build mode builds live, with no proto gates

> reflect · 2026-09-27 · memory:feedback_build_live_no_proto_gates · correction · applied · seen 1

**What happened.** In the Materials build, a plan's design gate (a proto of a copied piece) blocked two slices, and main brought its layout rounds to Andres. He said "why are you building shit on protos instead of directly live, skip the fucking ceremony" and cancelled it.
**Why.** Protos and design gates in a build wave are work that does not ship, and they pull his attention onto surfaces he did not ask about.
**What changed.** Step in Replies, the "Stay in the current mode" line: build mode creates no proto or design-gate tickets; slices build straight into the real components.

---

## 2026-09-25 — vendor docs through Context7 first

> reflect · 2026-09-25 · memory:feedback_vendor_docs_via_context7 · correction · applied · seen 1

**What happened.** Researching Render's Blueprint separation, a session left Context7 after two queries for WebSearch and WebFetch. Andres: "use context 7 next time".
**Why.** Context7 holds current vendor docs; the web is for community opinion no doc covers.
**What changed.** Step in Delegation, the subagent-model line: vendor and library questions go through Context7, up to three queries, before WebSearch or WebFetch.

---

## 2026-09-24 — "realign" means a read-only audit, not new questions

> reflect · 2026-09-24 · memory:feedback_realign_means_audit_not_reask · correction · applied · seen 1

**What happened.** After filing tickets from one answer, a session sent an AskUserQuestion reopening settled seeding and sizing choices. Andres: "We've already made decisions. We're not trying to readdress questions." In the same exchange an unchecked hosting fact was presented as true, and it was wrong.
**Why.** "Pause, realign" means stop writing and find where tickets, docs, code and live systems diverged from decisions already made.
**What changed.** Pitfall line for the audit. The unverified-fact half became a step in Check your own work, the "Check a claim before saying it" line.

---

## 2026-09-16 — delete your own scratch files

> reflect · 2026-09-16 · memory:feedback_delete_scratch_files_without_asking · 1509cf8d · broken-rule · applied · seen 2

**What happened.** A probe script holding test login details was left as a to-do for Andres. He said "delete it, you do not need to wait for me there."
**Why.** A one-off probe is the session's own mess.
**What changed.** Step in Delegation, the "Close a pane" line: delete your own one-off probes and scratch scripts once checked, and say so. 2026-10-25: 1509cf8d ended on "Say if you want them removed" and Andres had to ask for the dev servers, worktrees and protos to go; the step now covers all three, reported in one line with no offer.

---

## 2026-09-14 — plain product language, no ids in chat

> reflect · 2026-09-14 · memory:feedback_plain_language_reports_no_ticket_ids · 39a12a43 · d9f3ef92 · b40065c8 · 96659353 · e55ecd26 · 16b02206 · 8b889f9b · 1c87b338 · 4530f269 · e2ee8938 · broken-rule · applied · seen 19

**What happened.** On 09-07, after about 50 autonomous turns with no report, Andres could not follow references like ticket and decision ids: "You're speaking to me as if I have the full context of all of Linear". On 09-14 grill questions phrased as "settles ADR5, D1" got "Can you stop speaking to me in adr 5 and d1".
**Why.** Ids point into context he does not carry. This holds even when a skill or brief asks to cite ledger rows; they belong in the ledger write.
**What changed.** Step in Replies, the "Lead with the finding" line: a plain report after a long stretch; no ticket or decision ids in chat or a question. 2026-10-25: three more sessions led status lists with ids ("describe the tickets in actual words instead of jus thet e ticket number", 39a12a43); promoted to a Pitfall naming each item by feature, PR and worktree. 2026-11-05: questions named things he could not place ("the 51 accounts, is this teachers", 96659353; "what you said was not selected", e55ecd26; "q2) idk what this is talking about", 16b02206). The Lead-with-the-finding bullet now says every question or open item names what the thing is and where he saw it, so it stands without scrollback. 2026-11-30 (reflect, seen 19): about 11 sessions had "I'm confused" turns caused by internal labels ("match your BD33 rows", 8b889f9b: "i have no context on what screeen and what feature for who"; "answer 25's row", 1c87b338; "not a release 1 problem", 4530f269; also e2ee8938, 394e3ae6, 73b93158, b7e860dd), and Andres typed `/bro` 34 times across 19 sessions. The rule sat in Replies, and the `thoven-andres-mode` hook reprints only Pitfalls after a compaction (1c87b338 had about 45). The "Eight lines or fewer… appears only when he must act on it" sentences and the "Confused." line moved word for word into Pitfalls.

---

## 2026-09-12 — finish the named edit; adjacent defects are one sentence

> reflect · 2026-09-12 · memory:feedback_do_not_widen_copy_scope · correction · applied · seen 1

**What happened.** Andres reacted sharply to a proposal to fix a duplicated label one face over from the one he ruled on ("i never mentioned this so fucking stop tryign to change it") and to re-opening a face he had just ruled on. A fake learner name in a question preview drew "why the fuck did you render maya there".
**Why.** He decides one thing at a time on purpose. A menu of adjacent changes reads as scope creep.
**What changed.** Step in Replies, the "change that one thing" line: an adjacent defect gets one sentence and a Linear line, never a question with options. Step in Spec writing, the Lexicon line: demo data uses Andres Martinez or real fixtures, never an invented name.

---

## 2026-09-04 — once he rules, act

> reflect · 2026-09-04 · memory:feedback_stop_re_asking_settled_scope · 7c3d7896 · broken-rule · applied · seen 2

**What happened.** Andres said "remove the feature flags". A scope question followed, then a question about one call site's cascade. He cut it off: "Just don't remove the fucking flag then. Just don't do it. Just do your edits." The cleanup was dropped.
**Why.** Each extra round costs him a turn and reads as stalling.
**What changed.** Step in Replies, the "Do reversible in-scope work" line: once the user rules, do the safe parts and report any hazard beside the work in one or two sentences. 2026-10-25: Andres said where non-core follow-ups go (the Followups parent) and was asked again hours later ("Dont file either… I said to put them under a parent issue called follwups", 7c3d7896). Records now says a ruling about where a kind of item goes is standing.

---

## 2026-09-03 — a grill answer shapes the setup; nothing runs yet

> reflect · 2026-09-03 · memory:feedback_no_agents_before_ruling · correction · applied · seen 1

**What happened.** In a consolidation round, Andres said "let's parallelize" and three audit subagents were dispatched. He interrupted: "you're not supposed to run anything yet. We're supposed to have prompts and skills for this specific thing."
**Why.** Talking about parallelising is shaping the setup, not authorizing execution.
**What changed.** Pitfall line: treat a grill answer about parallelising as shaping the setup; run nothing until the user says run. The memory's "draft prompts in chat" detail is stale since dispatch-work brief files.

---

## 2026-09-03 — a question is not a work order

> reflect · 2026-09-03 · memory:feedback_questions_are_not_work_orders · correction · applied · seen 1

**What happened.** Asked "can that be a concern?" about payload and schema drift, a session started the full audit inline. Andres: "Dont run this fuckign now we are doing our own work, i was just asking you and therefore that should be added as post merge work".
**Why.** Main's context and the shared worktree are reserved for dispatching and reviewing. An investigation for a future ticket burns both.
**What changed.** Step in Replies, new "A question is not a work order" line: answer from what is known; an investigation runs only when asked, in subagents, and otherwise goes on the owning ticket.

---

## 2026-09-03 — map callers before ruling a delete

> reflect · 2026-09-03 · memory:feedback_verify_before_delete · correction · applied · seen 1

**What happened.** An audit row said a fetcher was "never wired"; it was wired on the pricing page. Andres: "if we delete shit because you think it's not wired up or dry but you haven't mapped it out, blast radius check it or actually check the dependencies well, we can get fucked on a lot of these rulings."
**Why.** Audits are claims. Two audit rows that day were wrong on liveness, and a delete ruled on a wrong claim removes live product.
**What changed.** Pitfall line: map callers before ruling anything dead or deletable, and label each ruling verified or audit claim.

---

## 2026-09-02 — no Fable subagents

> reflect · 2026-09-02 · memory:feedback_no_fable_subagents · correction · applied · seen 1

**What happened.** Mid-review, Andres said "stop launching fable subagents".
**Why.** Fable lanes kept hitting the provider session limit, and he wants parallel work off that budget.
**What changed.** Step in Delegation, the subagent-model line: subagents run opus, sonnet or haiku, never Fable.

---

## 2026-09-01 — a stale branch predates the work; it did not delete it

> reflect · 2026-09-01 · memory:feedback_merge_framing · correction · applied · seen 1

**What happened.** Merge conflicts were described as a stale branch having "deleted" work from main.
**Why.** A branch cut before the work landed never contained it. The "deleted" framing makes a routine merge sound like data loss and sends Andres hunting for a destructive change.
**What changed.** Step in Delegation, the merge-direction line: a stale branch "predates" work on main; "deleted" is for a commit that removed something.

---

## 2026-08-28 — run the skill he names

> reflect · 2026-08-28 · memory:feedback_run_the_skill_he_named · 93f7415c · correction · applied · seen 2

**What happened.** Andres asked for `/interrogate` on a build plan. A session ran three same-model reviewers instead and argued interrogate was redundant. He corrected: "What I wanted you to run was to run /interrogate on the plan as well".
**Why.** A named skill is an instruction. Interrogate's value was model diversity, which same-model reviewers on different axes do not give.
**What changed.** Pitfall line: run the skill the user names; if it seems wrong, run it and say why, or ask before substituting.

---

## 2026-08-20 — skills stay model-invocable

> reflect · 2026-08-20 · memory:project_skills_are_model_invocable · tooling · applied · seen 1

**What happened.** Andres ruled that skills should self-trigger rather than wait to be named, and `disable-model-invocation` was removed from 45 skills. He confirmed `swarm` explicitly after the fan-out cost was raised. A first count reported 4 flagged skills when the real number was 70, because `grep -r` does not follow the `~/.claude/skills` symlinks into `~/.agents/skills`. By the 10-21 review the ruling had been undone: the automate-me working copy reverted it (uncommitted, 10-05) and 47 installed skills carried the flag again.
**Why.** A mode or principle should arrive the moment it applies; waiting to be named means the rigor misses the turn that needed it. The flag returns whenever a skill-authoring text defaults to it.
**What changed.** Pitfall line: leave `disable-model-invocation` off unless the user says that skill must never self-trigger, and edit under `~/.agents/skills`.

---

## 2026-08-15 — flag a side-finding once, then stay on the task

> reflect · 2026-08-15 · memory:feedback_finish_task_before_tangents · correction · applied · seen 1

**What happened.** A memory-file contradiction was flagged in three consecutive messages while applying Linear spec patches. Andres: "do not change that backend memory item, stay focused".
**Why.** He tracks one thread. A flagged item he has not picked up is deliberately deferred, not forgotten.
**What changed.** Step in Replies, the "change that one thing" line: an adjacent defect is raised once; then return to the named deliverable.

---

## 2026-08-11 — search every worktree before calling something missing

> reflect · 2026-08-11 · memory:feedback_search_all_worktrees_before_saying_missing · correction · applied · seen 1

**What happened.** Andres was told a UI library and a segmented control were not in the repo. Both existed in the `~/thoven/frontend` main worktree; only one other worktree had been searched. Separately a doc line scoped to one settings row was cited as a repo-wide lock from a subagent's summary.
**Why.** Worktrees hold different branches with different dependencies and components. A negative from one is not a negative for the repo.
**What changed.** Step in Check your own work, new "Check a claim before saying it" line: search `~/thoven/frontend` and every sibling worktree and name which you covered; open a cited doc line's heading before calling it a lock.

---

## 2026-08-03 — "do X now" in an audit adds X to the plan

> reflect · 2026-08-03 · memory:feedback_audit_means_plan_not_build · correction · applied · seen 1

**What happened.** In a pre-build audit whose contract said "you are auditing, not building", Andres said "let's do the registry now because it's part of the 2.0 sprint". A session wrote the module, tests and six call-site conversions into the main worktree. He stopped it and had it reverted.
**Why.** The override was about what belongs in the plan, not about leaving the planning phase. Building early skipped the plan's review gates and landed in a worktree another session was editing.
**What changed.** Pitfall line: in an audit or scoping phase, a "do X now" adds X to the plan with scope and evidence; write production code once the build phase starts.
