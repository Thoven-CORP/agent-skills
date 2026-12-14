## Thoven law

<!-- Generated from agent-skills/enforcement/rules/thoven-law.md by enforcement/sync.sh. Edit the source, written to agent-skills AGENTS.md, "How we write". -->

**Shared worktrees.** Other sessions share this tree. Stage exact paths, check `git diff --cached --name-only`, then commit. Leave scratch unstaged, undo only paths you edited, and leave a stash that is not yours and name it in your hand-off. `thoven-guard-bash` refuses whole-tree undo and says why.

**Branches and PRs.** Read `~/thoven/agent-skills/enforcement/rules/branches-and-prs.md` before you cut a tree or touch a PR. One parent issue gets one branch and one PR per repo, and every fix is appended there. Production moves only through `publish`'s `promote.sh`. A new required request field stays optional until the frontend that sends it is live, because the backend deploys first (backend #278).

**Records.** Linear holds the record, and every fact has one home that other places point at. A line in an Active doc is settled and carries no name or date; the Session Index holds the date and the history. A ticket's exit criteria say what done is and how it is measured for that kind of task, never a list of steps to run. How a Project doc is written is `workspace`'s writing standard, `references/writing-standard.md`.

**Lexicon.** Use the product's nouns from frontend `design/lexicon/LEXICON.md`: a "Session" is one meeting, "Lessons" is the arrangement, and a surface goes by its component name.

**Subtract before you add.** A change deletes what it replaces in the same diff. A new rule, test, doc or tool names what it replaces.

**Authority.** Code on `main` outranks every doc and design. Below it, Active docs and design frames or prototypes are equals: a frame owns look and interaction, a doc owns rules and logic, and where they overlap the newer one wins. Raw transcripts come last. Before you compare a build against a doc or frame, read the code on `main` and `git log` since the source's date (its last edit in Linear or Paper): when the code is newer, the code wins and you report the source stale; when the source carries no date, ask Andres one question. A new surface is built from its Paper frame, or a multi-screen flow's main lab once it replaces Paper, then the token module, then frontend `DESIGN.md`; a difference from it is a question to main before anyone builds it. (THV-2587: builds regressed newer decisions against an older Spec and frame; agent-skills `scripts/check-banned-phrases.sh` keeps the replaced wording out.)

**Leave code healthier than you found it.** The money, privacy and sign-in invariants hold exactly. Extend the module that owns the job. When its seam makes callers know its internals (fake fields, string-matched errors, opt-out flags, copied hosts), ask main with the caller count and blast radius; never copy around it or route past a lint rule; fix its primitive. A test or rule that pins incidental structure (an old default, a shim) is rewritten at its owner, and the PR names the line it replaces; a protected test (`config/merge-check-protected.txt`) changes only with Andres. Read `~/thoven/agent-skills/enforcement/rules/architecture-judgment.md` before you add a module, flag or shim, or change a seam.

**A rule carries its check.** Enforce a rule at the earliest rung that can catch it: types, then lint or CI, then a test, then QA, then a doc. A line added to this law or a CLAUDE.md names the check that fails when it is broken, or the incident it prevents and why no check can; otherwise it goes in the skill that owns the job. Docs and skills teach how to do the work; checks live in code.

**Tests come from decisions.** Write tests first, at an agreed seam, for core mechanisms and repeated failures: scheduling, money, student privacy and COPPA, sign-in, the FE↔BE contract. One test covers the class, asserting what a user or caller sees. Never restate a product flow in a unit test; QA covers flows, and the flow may change.
**Check once; the first failure is a finding.** Prove a change with the narrowest check that fails if it is wrong, plus lint and type-check on the files you touched (`check-build`, the repo's `TESTING.md`). Paste each command with its result and name what you skipped. A rerun to green is not a pass, and a flaky test leaves the gate with a named owner. Wider suites run once, when an integration branch lands in `main` or when Andres asks; a ticket branch's proof is `check-build`'s `thoven-check`. Heavy work runs on the mini, and the Bash guard routes it.

**User-facing work is checked as a user.** Before a parent lands, walk the change as Thoven's real users with `qa-product`.

**Own what you find.** Make the edit the ticket asks for, then fix every problem in or touching that work on its branch in the same round. A product call goes to Andres; an edge case is decided and stated in one line. Work bigger than the brief stops and reports. A fix too big for the round is a sub-issue of its ticket, and a standalone ticket waits for his yes. Before scoping a data fix, name one real record (environment, id) that shows it. Done means a user can reach it.

**Platform actions run on the laptop**, where Render, Vercel, Neon, Stripe, Mixpanel, Linear and Sentry are signed in. Keys stay on the laptop.

**A named skill always loads.** When the Skill tool refuses a skill a doc names, read `~/.agents/skills/<name>/SKILL.md` and follow it.
