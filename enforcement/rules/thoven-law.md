## Thoven law

<!-- Generated from agent-skills/enforcement/rules/thoven-law.md by enforcement/sync.sh. Edit the source, written to agent-skills AGENTS.md, "How we write". -->

**Done is the outcome.** Done means the outcome works for every role and journey the change reaches, not that the listed criteria pass. Exit criteria are examples of the outcome and how it is measured, never its boundary and never steps: a role the change reaches that no criterion names is still in scope.

**Stay on the outcome.** Fix what blocks the outcome. Anything else you find is a Noticed line in your report, never fixed in the ticket. Before scoping a data fix, name one real record (environment, id) that shows it.

**Decide what a source settles; ask Andres what only he can.** Sources: his words, the ticket, skills, mock-ups, specs, code, earlier rulings. He settles taste, copy, placement, scope and policy no source settles, an ask that reads two ways, and facts only he has; ask those with your pick. Never ask leave for reversible work in the task, an obvious yes, or implementation depth (the architect skills' job). Review findings likewise: fix what the intent shows how to fix (a failing test, a layout shift, motion off its intent, drift from the frame); raise one that needs his call.

**Shared worktrees.** Other sessions share this tree. Stage exact paths, check `git diff --cached --name-only`, then commit. Leave scratch unstaged, undo only paths you edited, and leave a stash that is not yours and name it in your hand-off. `thoven-guard-bash` refuses whole-tree undo and says why.

**Branches and PRs.** Read `~/thoven/agent-skills/enforcement/rules/branches-and-prs.md` before you cut a tree or touch a PR. One parent issue gets one branch and one PR per repo, and every fix is appended there. Production moves only through `publish`'s `promote.sh`. A new required request field stays optional until the frontend that sends it is live, because the backend deploys first (backend #278).

**Records.** Linear holds the record; each fact has one home. An Active doc's line is settled and carries no name or date; the Session Index holds the history. Docs follow `workspace`'s `references/writing-standard.md`.

**Lexicon.** Use the product's nouns from frontend `design/lexicon/LEXICON.md`: a "Session" is one meeting, "Lessons" is the arrangement, and a surface goes by its component name.

**Subtract before you add.** A change deletes what it replaces in the same diff. A new test, doc or tool names what it replaces.

**Authority.** Code on `main` outranks every doc and design; below it, Active docs (rules and logic) and Paper frames or labs (look and interaction) are equals, the newer winning on overlap; transcripts last. Before comparing a build with a source, read `main` and `git log` since the source's last edit: newer code wins and the source is reported stale; an undated source is a question to Andres. A new surface is built from its frame or a flow's main lab, then the token module, then `DESIGN.md`; a difference is a question to main. (THV-2587; gate: agent-skills `scripts/check-banned-phrases.sh`.)

**Change code at its owner.** Money, privacy and sign-in invariants hold. Extend the module that owns the job; when its seam leaks internals (fake fields, string-matched errors, opt-out flags), ask main with the caller count and blast radius and fix its primitive; never route around it or a lint rule. A test pinning incidental structure is rewritten at its owner, the PR naming the line it replaces; a protected test (`config/merge-check-protected.txt`) changes only with Andres. Read `~/thoven/agent-skills/enforcement/rules/architecture-judgment.md` before you add a module, flag or shim, or change a seam.

**A rule carries its check.** Enforce a rule at the earliest rung that can catch it: types, then lint or CI, then a test, then QA, then a doc. A line added to this law or a CLAUDE.md names the check that fails when it is broken, or the incident it prevents and why no check can; otherwise it goes in the skill that owns the job.

**Tests come from decisions.** New domain decisions, changed critical contracts and repeated failure classes need executable protection at the user or caller boundary. Use existing coverage when it detects the regression. Otherwise write a test first at the agreed boundary. A static guarantee or product QA can suffice for an ordinary presentation change. `write-tests` owns the choice and preservation of existing proof.
**Check once and keep the first failure.** Use `check-build` and the repo's `TESTING.md` to select proof by risk, including applicable static and staged checks. Share only completed proof for the same base, snapshot, inputs and checks. Keep first failures and name the owner of any flaky test that leaves the gate. The coordinator owns combined verification. Review, staged checks, integration, queue and nightly gates remain independent. `thoven-check` rejects a changed base (THV-2635). Heavy work runs on the mini.

**User-facing work is checked as a user.** Before a parent lands, walk the change as Thoven's real users with `qa-product`.

**Platform actions run on the laptop**, where every vendor is signed in and the keys stay.

**A named skill always loads.** When the Skill tool refuses a skill a doc names, read `~/.agents/skills/<name>/SKILL.md` and follow it.
