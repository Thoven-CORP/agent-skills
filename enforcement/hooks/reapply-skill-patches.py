#!/usr/bin/env python3
"""Re-apply local fixes to third-party skills in ~/.agents/skills and ~/.claude/skills.

`npx skills` installs each skill into BOTH directories; Claude Code reads
~/.claude/skills first, so a fix applied to only one copy is shadowed.

`npx skills update` overwrites those trees whenever upstream changes, silently
reverting anything fixed by hand. This runs at SessionStart and puts the fixes
back. It is idempotent and stays quiet unless it changed something or a patch
went stale.

Five parts:
  A. Names — a skill whose frontmatter `name:` is not kebab-case gets it
     rewritten to its directory name. Claude Code resolves skills by directory,
     but the slash-command picker filters on the frontmatter name, so a name
     like "Poteto Mode" makes /poteto-mode unfindable.
  B. Text patches — string replacements for skills that reference leaf skills
     under a name that does not resolve here, or that carry a step Andres took
     out of the default flow. Applied to SKILL.md and to every
     playbook and reference file beside it, because a router's real routing
     table is spread across those.
  C. Model invocation — a router skill can only route to skills the model is
     allowed to invoke on its own. Upstream ships most leaf skills with
     `disable-model-invocation: true`, which turns every line that says "use the
     X skill" into a dead reference. This reads the router's own text each run
     and clears that flag on exactly the skills it names, so an upstream update
     that adds a route unblocks that route too.
  D. Resolution — report a name the router points at that no longer exists.
     Upstream renaming a leaf skill is otherwise a silent failure: the router
     keeps telling the model to use a skill that is not there.
  E. Blocking — every other skill in ~/.agents/skills and ~/.claude/skills gets
     `disable-model-invocation: true`. A reinstall ships Thoven skills without
     the flag, and with ~270 open the harness drops descriptions from the skill
     list, so the model sees names it cannot match (reflect 2026-11-05). Refuses
     to run when skills-invocable.txt is missing or empty.

A targeted patch that matches neither its old nor its new text is reported as
STALE: upstream rewrote the line and the patch needs re-authoring.
"""

import re
import sys
from pathlib import Path

# Every skill tree on this machine. Claude Code reads ~/.claude/skills, Cursor
# reads ~/.cursor/skills, Codex reads ~/.codex/skills, and ~/.agents is the
# shared tree the other two symlink into. `npx skills` writes several of them,
# so a fix applied to one copy is shadowed in whichever harness reads another.
SKILL_DIRS = [
    Path.home() / ".agents" / "skills",
    Path.home() / ".agents" / "skills-on-demand",
    Path.home() / ".claude" / "skills",
    Path.home() / ".cursor" / "skills",
    Path.home() / ".codex" / "skills",
]
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

# (skill, old, new) — `old` is upstream's text, `new` is what we want locally.
PATCHES = [
    # THV-2558: poteto-mode autopilot-full hands off status to catch-up so ketchup stays explicit /ketchup-only.
    (
        "poteto-mode",
        "**ketchup** skill",
        "**catch-up** skill",
    ),
    # THV-2338: figure-it-out merged into orchestrate's design-a-workflow.
    (
        "poteto-mode",
        "belongs to the **figure-it-out** skill",
        "belongs to the **orchestrate** skill's design-a-workflow",
    ),
    # THV-2338: better-writing folded into thoven-branding; better-motion is cut, animate owns motion.
    (
        "better-typography",
        "The words belong to `better-writing`",
        "The words belong to `thoven-branding`",
    ),
    (
        "better-layout",
        "The words themselves belong to `better-writing`",
        "The words themselves belong to `thoven-branding`",
    ),
    (
        "better-layout",
        "and animation to `better-motion`",
        "and animation to `animate`",
    ),
    (
        "better-interface",
        "copy to `better-writing`",
        "copy to `thoven-branding`",
    ),
    (
        "better-interface",
        "3. `better-writing`",
        "3. `thoven-branding`",
    ),
    (
        "better-interface",
        "and motion to `better-motion`",
        "and motion to `animate`",
    ),
    (
        "better-accessibility",
        "wording belong to `better-writing`",
        "wording belong to `thoven-branding`",
    ),
    (
        "better-accessibility",
        "Animation recipes belong to `better-motion`",
        "Animation recipes belong to `animate`",
    ),
    (
        "better-interface",
        "7. `better-motion`",
        "7. `animate`",
    ),
    (
        "better-ui",
        "every other animation belong to `better-motion`",
        "every other animation belong to `animate`",
    ),
    (
        "better-typography",
        "its motion is `better-motion`'s",
        "its motion is `animate`'s",
    ),
    # THV-2338: tdd is cut; write-tests owns the failing-test-first cadence.
    (
        "poteto-mode",
        "See the **tdd** skill for the failing-test-first cadence",
        "See the **write-tests** skill for the failing-test-first cadence",
    ),
    (
        "poteto-mode",
        "the `deslop` skill from the `cursor-team-kit` plugin (`/deslop`)",
        "the **deslop** skill (`/deslop`)",
    ),
    # Review cost cuts (Andres, 2026-11-08 usage audit): deslop and no-comments run
    # only when asked, and the architect/arena panels are sized to the ticket. The
    # deslop `old` strings assume the patch above, so they stay below it.
    (
        "poteto-mode",
        "- Before commit → `/deslop` from the `cursor-team-kit` plugin. Before review → **no-comments**.",
        "- The user asks for a slop pass → the **deslop** skill (`/deslop`); a comment pass → the **no-comments** skill (`/no-comments`). Neither runs by default.",
    ),
    (
        "poteto-mode",
        "The code is ready only after the slop-strip (the **deslop** skill (`/deslop`)) and the `/no-comments` pass, so the full swarm runs on finished code.",
        "The slop-strip (the **deslop** skill (`/deslop`)) and the `/no-comments` pass run only when the user asks.",
    ),
    # Upstream's 2026-11 rewrite folded the "**PRs.**" paragraph, the subagent-PR line and the
    # pre-commit checklist item into opening-a-pr.md's one sentence, so those three patches are
    # replaced by this one.
    (
        "poteto-mode",
        "Run `/deslop` from `cursor-team-kit` over the diff before commit.",
        "Run `/deslop` and `/no-comments` only when the user asks.",
    ),
    (
        "poteto-mode",
        "Across a function boundary → **architect**.",
        "Across a function boundary on a ticket that spans more than one surface → **architect**; a single-surface ticket names its shape inline.",
    ),
    (
        "poteto-mode",
        "2. `architect` for the shape.\n",
        "2. `architect` for the shape when the ticket spans more than one surface. A single-surface ticket names its shape inline and runs no panel.\n",
    ),
    (
        "poteto-mode",
        "When the implementation admits multiple valid shapes (error handling, abstraction layer, test structure), delegate via the **arena** skill instead",
        "When a multi-surface implementation admits multiple valid shapes (error handling, abstraction layer, test structure), delegate via the **arena** skill instead",
    ),
    (
        "poteto-mode",
        "the **create-skill** skill (Cursor's built-in for authoring SKILL.md files)",
        "the **writing-for-agents** skill (for authoring SKILL.md files)",
    ),
    (
        "poteto-mode",
        "[the Claude Code adapter](../../docs/harness/claude-code.md)",
        "[the Claude Code adapter](~/thoven/agent-skills/enforcement/config/pstack-claude-code.md)",
    ),
    (
        "poteto-help",
        "[the Claude Code adapter](../../docs/harness/claude-code.md)",
        "[the Claude Code adapter](~/thoven/agent-skills/enforcement/config/pstack-claude-code.md)",
    ),
    (
        "create-formal-verification-skill",
        "[the Claude Code adapter](../../docs/harness/claude-code.md)",
        "[the Claude Code adapter](~/thoven/agent-skills/enforcement/config/pstack-claude-code.md)",
    ),
    (
        "maintain-formal-verification-skill",
        "[the Claude Code adapter](../../docs/harness/claude-code.md)",
        "[the Claude Code adapter](~/thoven/agent-skills/enforcement/config/pstack-claude-code.md)",
    ),
    (
        "poteto-help",
        "- No `~/.cursor/rules/pstack-models.mdc` means `/setup-pstack` hasn't run for this user, so every role uses its default model.",
        "- Models come from `~/.claude/pstack-models.md`, which Andres sets by hand. Point a model or budget question at that file, not at `/setup-pstack`.",
    ),
    (
        "poteto-help",
        "Rerun `/setup-pstack` and pick a smaller budget or cheaper models.",
        "Lower the budget or the tiers in `~/.claude/pstack-models.md`.",
    ),
    (
        "poteto-help",
        "it also installs in Claude Code with `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins`. There, each command takes a `pstack:` prefix, such as `/pstack:poteto-mode`. The [Claude Code adapter](../../docs/harness/claude-code.md)",
        "on this machine `npx skills` installs each pstack skill on its own, so a command has no `pstack:` prefix, such as `/poteto-mode`. The [Claude Code adapter](~/thoven/agent-skills/enforcement/config/pstack-claude-code.md)",
    ),
    (
        "poteto-help",
        "- `/loop` and `/create-skill` are Cursor built-ins.",
        "- `/loop` is a Claude Code skill here. In place of Cursor's `/create-skill`, use the **writing-for-agents** skill.",
    ),
    (
        "ketchup",
        "a Mermaid diagram, a chart or diagram from `/visualize`, or a generated image",
        "an HTML page built with the **visual-artifacts** skill, a chart from the **dataviz** skill, or a generated image",
    ),
    (
        "ketchup",
        "Draw diagrams and charts from facts you have: a Mermaid diagram for how things connect and a `/visualize` chart for numbers.",
        "Draw diagrams and charts from facts you have: one HTML page built with the **visual-artifacts** skill for how things connect, and a **dataviz** chart for numbers. Mermaid does not render in this terminal.",
    ),
    (
        "deslop",
        "description: Remove AI-generated code slop and clean up code style",
        "description: Remove AI-generated slop from the current branch's diff vs main — stray/over-explanatory comments, defensive try/catch on trusted paths, `any` casts that only silence types, needless deep nesting. Surgical and behavior-preserving. Use right after generating code, before review; pair with `/simplify` for active deletion or `thermo-nuclear-code-quality-review` for read-only structural audit.",
    ),
    (
        "deslop",
        "pair with `thermo-nuclear-code-quality-review` for a structural pass.",
        "pair with `/simplify` for active deletion or `thermo-nuclear-code-quality-review` for read-only structural audit.",
    ),
    (
        "show-me",
        "Match the product's colors, type, spacing, and components; use real labels and data; support desktop and mobile.",
        "Build it with the **visual-artifacts** skill and use real labels and data.",
    ),
    (
        "teach",
        "A mermaid diagram fits a flow or structure where the labels carry the meaning.",
        "A mermaid diagram fits a flow or structure where the labels carry the meaning. Mermaid does not render in the terminal, so put the series in one HTML page built with the **visual-artifacts** skill.",
    ),
    # Paper is the build source (Andres, 2026-11-08): the design's own values win over the
    # project's tokens, a shared component changes to fit the frame, and every difference
    # left is a reported row or a question. The rule's home is Thoven law, Authority.
    (
        "build-design",
        "description: Builds UI from a Figma file or a design image so it matches the design, using the project's existing tokens and components.",
        "description: Builds UI from a Paper or Figma file or a design image so it matches the design, building each frame from its own values and changing the project's components where a frame needs it.",
    ),
    (
        "build-design",
        "A Figma link means the Figma MCP.",
        "A Paper file or frame means the Paper MCP: `get_jsx` and `get_computed_styles` for each frame at each width, desktop and phone frames both, with `get_screenshot` beside them. Those values are exact. In Thoven, Paper is the build source and the design system is reference (`andres-mode`, Parity). A Figma link means the Figma MCP.",
    ),
    # The build source is the law's Authority (Andres, 2026-11-20): a multi-screen
    # flow's main lab replaces Paper once its frames are final. Applies after the patch above.
    (
        "build-design",
        "In Thoven, Paper is the build source and the design system is reference (`andres-mode`, Parity).",
        "In Thoven, the build source is each Paper frame's own values, or a multi-screen flow's main lab once it replaces Paper; Thoven law's Authority says when the code on `main` is newer and the frame is reported stale, not built. The design system is reference.",
    ),
    (
        "build-design",
        "| A raw value with no token | The nearest existing token, listed in the report as rounded |",
        "| A raw value with no token | The design's own value, listed in the report |",
    ),
    (
        "build-design",
        "| A component instance | The project's component of that name, with the variant the design shows |",
        "| A component instance | The project's component of that name, with the variant the design shows, changed (or its global component changed) where the frame needs it |",
    ),
    (
        "build-design",
        "| A component instance with no project equivalent | Plain markup in place, listed as a deviation, and ask whether a component should exist |",
        "| A component instance with no project equivalent | A new component built with `building-components` when it repeats, plain markup when it does not, listed in the report |",
    ),
    (
        "build-design",
        "Never add a token, a component variant or an arbitrary value to hit a number. Stop and ask which way to go when rounding would visibly change the design. That means more than 2px on spacing or size, or a color landing on a different step.",
        "Hit the design's number. Use a token where it equals the value and the design's value where none does; change the shared component when the frame needs it. A project scan or test that refuses a design value gets one allowlist entry naming the design node and the reason. A layout, spacing, height or colour difference you would leave is a question for the user before you build it.",
    ),
    (
        "build-design",
        "A state the file does not draw is not yours to design. Leave it to the existing component's default and list it as missing.",
        "A state the file does not draw (loading, empty, error) takes the project's existing pattern for it, and is listed as built from the system. Widths between the frames reflow by component best practice; say how.",
    ),
    (
        "build-design",
        "This step is done when every remaining difference is a rounding or a question.",
        "This step is done when every remaining difference is a row in the report with its reason, or a question.",
    ),
    (
        "build-design",
        "| Title size | 15px | `text-sm`, 14px | Rounded to token |",
        "| Title size | 15px | `text-[15px]` | Design value, no 15px token |",
    ),
    (
        "build-design",
        "Then list, one line each, and omit a list with nothing in it:",
        "Each row that is not Matches says why: not built yet, a spec rule, a production need, or a fix to an unpolished frame (a wrong icon or chevron). A visual verdict of MATCH or NO per state comes from someone who did not build it.\n\nThen list, one line each, and omit a list with nothing in it:",
    ),
    (
        "build-design",
        "| An arbitrary utility such as `w-[343px]` or a raw hex in the diff | Map it to a token, or ask if rounding shows |",
        "| A value rounded to a token the design does not use | Build the design's value; use a token only where it equals it |",
    ),
    (
        "build-design",
        "| A loading or error branch the design never drew | Remove it, keep the default and list it as missing |",
        "| A loading or error branch the design never drew, styled your own way | Build it from the project's existing pattern and list it |",
    ),
    (
        "building-components",
        "## References\n",
        "## Thoven tabs\n\nUse `UnderlineTabs` from `components/ui/underline-tabs.tsx` for section navigation. Follow the Controls section of the frontend `DESIGN.md` for routes, view switches and in-page panels. The generic ARIA examples below are for reference only.\n\n## References\n",
    ),
    (
        "building-components",
        "- Setting up design tokens and theming systems\n",
        "- Setting up design tokens and theming systems\n- Changing a shared component because a Paper or Figma frame needs a value it cannot express: change the component to the frame's values, never bend the frame to the component, and keep its other callers working\n",
    ),
    # Project documents (Andres, 2026-11-12 grill): the arena judges a design by the Architecture
    # document's four fixed measures, and its choice lands in that document. THV-1701's arena ranked
    # "parallel build" first and dropped a module move, so the old wizard model shipped as dead code.
    # Upstream's architect is now one paragraph with no Phase A, runner prompt or rationale template,
    # so the two patches that hung off those lines are one patch on its arena sentence.
    (
        "architect",
        "For a large or contested design, run the **arena** skill instead of sketching alone.",
        "For a large or contested design, run the **arena** skill instead of sketching alone.\n\n"
        "In a Thoven Project, the Project's Architecture document is an input: what it already decides binds, and the design covers what it leaves open. "
        "Judge the candidate shapes by the Architecture's four fixed measures, in this order: builds on what exists before adding; one job per module, behind a small interface; simple over clever; each unit provable on its own. "
        "Under the first, each concern builds on the module that does that job today, named by path, or the candidate names what replaces that module and where its callers go. "
        "Score on these four alone. Which units can be built at the same time is the Units table's Alongside column, filled after the shape is chosen, and never a measure. "
        "Every structural difference between candidates (a module added, moved, merged or deleted) is grafted or rejected by name with one line of why, "
        "and a candidate that contradicts the Architecture document goes to main as a finding. "
        "The chosen design goes into the Project's Architecture document: the Shape paragraph, one Units row per unit, and the Data and contract section. "
        "A choice that breaks one of the four measures says so beside it, with its reason. The synthesis note and the candidate folders stay scratch. Thoven law's Authority says which source wins when the code, a doc and a frame disagree.",
    ),
    # Reflect 2026-11-18 (session d515ee1a). blast-radius never fired when a kill switch was
    # retired or a root-cause fix was declined on an unchecked risk.
    (
        "blast-radius",
        "or reviewing a small diff you don't trust.",
        "reviewing a small diff you don't trust, retiring or removing a flag or kill switch, or declining a root-cause fix because it touches a shared model or association.",
    ),
    # The org has no GitHub repo connected, so `Fixes <ID>` links nothing, and "next release"
    # pinned a release older than the fix. Ranking by raw counts hid that 3 of 4 issues were staging-only.
    (
        "sentry-debug-issue",
        "Don\u2019t just flip the issue status \u2014 resolve the issue *with the fix*.",
        "Don\u2019t just flip the issue status. Check first that the repo is connected to Sentry: without it `Fixes <ID>` links nothing and `update_issue` with `inCommit` fails with \"Unable to find the given repository\". Then say so at PR time, leave the issue unresolved with a note naming the PR, and resolve `inRelease` against the deployed release after `/publish`. `resolvedInNextRelease` pins the latest release Sentry has seen, which can predate the fix, and `inRelease` is refused on a resolved issue, so reopen it first. Where it is connected, resolve the issue *with the fix*.",
    ),
    (
        "sentry-debug-issue",
        "When a search returns several candidates, ",
        "Rank several issues only after filtering `environment:production` (or splitting each by environment): staging traffic can dominate raw counts. With several candidates, ",
    ),
    # Teaching a product's own code: the arc is a request's path, and a comparison that maps to named code lands.
    (
        "teach",
        "Walk through what happens as the person does the thing (opens a long chat, scrolls up) when that is what makes it land.",
        "When it makes the idea land, walk the path of a request as the person triggers it (opens a long chat, scrolls up): screen, server, serializer, database. A recap of each change is reference, not teaching.",
    ),
    (
        "teach",
        "State the concrete mechanism, not a metaphor, a framing, or a preview of what is coming.",
        "State the concrete mechanism, not a framing or a preview of what is coming. An everyday comparison is fine when each part of it maps to a named piece of the code.",
    ),
    # THV-2326: a dispatched build's board thread is its one log (dispatch-work, THV-2217), so
    # pstack's evidence files, resume files and decision trails point there inside a build.
    (
        "poteto-mode",
        "- Put evidence logs, run histories and long tables in a file or a PR comment, and link to them from the body.",
        "- Put evidence, run histories and long tables in your board thread as replies (`kind=check`, captures attached); write no evidence file. The PR body carries the summary picture and the before and after captures, as `~/thoven/agent-skills/enforcement/rules/branches-and-prs.md` \"PR body\" says, and links the thread for the rest.",
    ),
    (
        "poteto-mode",
        "For the compaction trigger write it to a file like `/tmp/<slug>-resume.md`.",
        "For the compaction trigger write it to a file like `/tmp/<slug>-resume.md`, or, in a dispatched build, as a reply in its board thread.",
    ),
    (
        "poteto-mode",
        "Checkpoint every iteration via the **show-me-your-work** skill,",
        "Checkpoint every iteration via the **show-me-your-work** skill (in a dispatched build, a `kind=claim` or `kind=check` thread reply instead),",
    ),
    (
        "poteto-mode",
        "per the **show-me-your-work** skill, then push each finished unit",
        "per the **show-me-your-work** skill (in a dispatched build, a `kind=claim` or `kind=check` thread reply instead), then push each finished unit",
    ),
    # Contracts vs quirks: a refactor holds the named contracts, and old structure is free to change.
    (
        "poteto-mode",
        "**You own the contract. The structure changes. The behavior does not.**",
        "**You own the contracts. The structure changes. The contracts hold.**",
    ),
    (
        "poteto-mode",
        "1. Pin the behavior contract first. Trace the affected subsystem to learn the contract, then write a characterization test, snapshot, or equivalence harness that captures current behavior before any structure moves. If the area has no coverage, write the pin before touching structure. Type check and lint are not a pin.",
        "1. Pin the contracts first: the Spec's rules, the money, privacy and sign-in invariants, and the flows Andres named. Trace the affected subsystem to find which apply, and have a test or check hold each at its seam. Current structure and incidental behavior are free to change; a behavior the Spec does not name goes to main in one line. Type check and lint are not a pin.",
    ),
    (
        "poteto-mode",
        "Move in small behavior-preserving steps, each keeping the pin green.",
        "Move in small steps, each keeping the contract tests green.",
    ),
    (
        "poteto-mode",
        "6. Prove behavior is unchanged on the real artifact, not \"it compiles\"",
        "6. Prove each contract holds on the real artifact, not \"it compiles\"",
    ),
    (
        "poteto-mode",
        "run an equivalence check: a script that diffs old-vs-new outputs, a recorded baseline replayed against the new code, or a smoke run",
        "run a contract check: a script that diffs old-vs-new outputs for the fields the contracts name, or a smoke run",
    ),
    (
        "poteto-mode",
        "the structure that changed, the pin you held it against, the equivalence proof,",
        "the structure that changed, the contracts you held it to, the proof each holds, each test or rule you rewrote and the line that supersedes it,",
    ),
    (
        "principle-laziness-protocol",
        "**Minimize the diff.** Make the smallest change that solves the problem.",
        "**Reach the target shape with the smallest change.**",
    ),
    (
        "principle-laziness-protocol",
        "Bias toward deletion and the smallest change that solves the problem.",
        "Bias toward deletion and the smallest change that reaches the target shape.",
    ),
    (
        "poteto-mode",
        "so each behavior-preserving slice stays green before the next.",
        "so each slice keeps the contracts green before the next.",
    ),
    (
        "poteto-mode",
        "the names being moved, the behavior to hold)",
        "the names being moved, the contracts to hold)",
    ),
    # Build-loop pass 2 (Andres, 2026-12-15): done is the outcome for every role and journey (law,
    # "Done is the outcome"), other finds are Noticed lines ("Stay on the outcome"), proof fits the
    # change (check-build), a subagent runs when it pays, and PR bodies come from /file-pr.
    (
        "poteto-mode",
        "- The bar in your kickoff is the whole bar. Add no check, gate, sign-off or review round above it.\n- With no bar stated, the change must be no worse than its base and pass its own tests.\n- Hold or block only for a failing run at this head or a bug a user would hit. Report a problem the base already has in one line.\n",
        "- Done means the kickoff's outcome works for every role and journey it reaches; its criteria are examples, never the boundary (Thoven law, \"Done is the outcome\"). Add no gate, sign-off or review round above the kickoff's.\n- Hold or block only for a failing run at this head or a bug a user would hit. Anything else you find, a problem the base already has included, is a Noticed line in your report, never fixed in this change (law, \"Stay on the outcome\").\n",
    ),
    (
        "poteto-mode",
        "- PR title: `type(scope): subject`.\n- PR body: 40 lines at most, with these `##` headings in this order, empty ones dropped: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`.\n",
        "- PR title: `type(scope): subject`. Write the body with `/file-pr`.\n",
    ),
    (
        "poteto-mode",
        "Delegate investigation and the fix to subagents, stay in the lead. Pick each subagent's reasoning level for the job, per the Subagents section.",
        "Hand investigation or the fix to a subagent when it pays (a fresh context, or hypotheses tested in parallel), and stay in the lead.",
    ),
    (
        "poteto-mode",
        "Delegate implementation to a subagent using your configured bug-fix model (default `claude-opus-5-5-xhigh-fast`) with a specific scope.",
        "A delegated fix gets a specific scope.",
    ),
    (
        "poteto-mode",
        "5. Stage the commits so the failing repro lands before the fix in git history. See the **write-tests** skill for the failing-test-first cadence when the bug has a cheap local test path. Skip it when the test would be expensive, integration-heavy, or unclear.\n   This is the canonical **sequence-verifiable-units** principle skill, the failing test first and the fix on top.",
        "5. A repro earns a committed test only for a core mechanism or a repeated failure. See the **write-tests** skill for the failing-test-first cadence; that test lands before the fix in git history (principle-sequence-verifiable-units). Otherwise step 4's repro output is the proof.",
    ),
    (
        "poteto-mode",
        "3. Write the throughput checkpoint as four todo items. A dimension that genuinely does not apply (single file, no fan-out) keeps its item with `n/a: <reason>` rather than being dropped:\n   - **Blocking first steps.** Gates run before fan-out.\n   - **Independent workstreams.** Disjoint files, services, or layers parallelize. Shared writes serialize.\n   - **Shared mutable state.** Default to splitting the target (the **separate-before-serializing-shared-state** principle skill). Serialize only for real invariants.\n   - **Smallest safe decomposition.** If one worker is best, name why.\n4. Delegate code-writing to a subagent using your configured feature model (default `claude-opus-5-5-xhigh-fast`) with a specific scope (file paths, named data shape and its organizing structure per **principle-model-the-domain**, a state machine over scattered booleans, a table/registry over branching, a typed model over repeated shape assumptions, chosen before the delegate writes logic, and success criteria). Pick each subagent's reasoning level for the job, per the Subagents section. When a multi-surface implementation admits multiple valid shapes (error handling, abstraction layer, test structure), delegate via the **arena** skill instead so the runners surface the alternatives and the cross-judge guards the pick. Mandatory: no skip-with-reason escape, and Laziness Protocol does not override it (the gain is review separation, not lines saved). A subagent forbidden to spawn satisfies this by owning the diff directly with the same review separation. No \"standing by\" reply that waits on a nested agent. Surgical edits, re-ground against the source for upstream-derived files. Port shared-primitive improvements to all consumers and verify each. Commit liberally.\n5. Verify on the matching surface. \"Inconclusive\" or wrong-surface is not a pass. Flag it.\n",
        "3. Decide what runs in parallel: gates before fan-out, disjoint files, services or layers in parallel, and shared writes split per the **separate-before-serializing-shared-state** principle skill, serialized only for a real invariant.\n4. Name the data shape and its organizing structure per **principle-model-the-domain** (a state machine over scattered booleans, a table or registry over branching, a typed model over repeated shape assumptions) before logic is written. Delegate code-writing to a subagent when it pays (a fresh context, or parallel slices), with a specific scope: file paths, that shape, and the outcome for each role it reaches. When a multi-surface implementation admits multiple valid shapes (error handling, abstraction layer, test structure), delegate via the **arena** skill instead so the runners surface the alternatives and the cross-judge guards the pick. Surgical edits, re-ground against the source for upstream-derived files. Port shared-primitive improvements to all consumers and verify each. Commit liberally.\n5. Prove the outcome on the matching surface for each role and journey it reaches (in Thoven, the **check-build** skill). \"Inconclusive\" or wrong-surface is not a pass. Flag it.\n",
    ),
    (
        "poteto-mode",
        "Code-coupled work (one feature, one migration) goes to a single owner with the checkpoint inline. That owner fans out internally after the blocking phase. Parent-level fan-out is for slices that produce independent artifacts (audits, cross-subsystem investigations, competing experiments). Rewrite the checkpoint at phase boundaries. Spawn a fresh owner rather than chaining interrupts.\n\n**Reply:** what you built, what you chose and why, the throughput checkpoint, open decisions.",
        "Code-coupled work (one feature, one migration) goes to a single owner, which fans out after the blocking phase. Parent-level fan-out is for slices that produce independent artifacts (audits, cross-subsystem investigations, competing experiments). Spawn a fresh owner rather than chaining interrupts.\n\n**Reply:** what you built, what you chose and why, the proof per journey, open decisions.",
    ),
    (
        "poteto-mode",
        "Delegate the mechanical edits to a subagent using your configured refactoring model (default `claude-opus-5-5-xhigh-fast`) with a specific scope (file paths, the names being moved, the contracts to hold). Pick each subagent's reasoning level for the job, per the Subagents section.",
        "Delegate the mechanical edits to a subagent when it pays, with a specific scope (file paths, the names being moved, the contracts to hold).",
    ),
    (
        "poteto-mode",
        "Body: a one-minute briefing under 40 lines with these `##` headings in order, dropping empty ones: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (only rejected alternatives a reviewer would otherwise ask about), `## Blast Radius`, `## Verification`.",
        "Write the body with `/file-pr`, as `~/thoven/agent-skills/enforcement/rules/branches-and-prs.md` \"PR body\" says.",
    ),
    (
        "poteto-mode",
        "One verifier per PR, each a Cursor cloud agent, runs the change the way a user would",
        "One verifier per PR, an agent that did not write it, walks each journey the change reaches the way a user would",
    ),
    (
        "poteto-mode",
        "with `origin pr merge <pr>` or `gh pr merge <pr> --squash`.",
        "with `origin pr merge <pr>` or `gh pr merge <pr> --auto` (bare: Thoven's `main` refuses `--squash`).",
    ),
    (
        "poteto-mode",
        "(tests green, repro fixed, all N PRs merged, pixel-diff zero)",
        "(the outcome proven for each journey it reaches, repro fixed, all N PRs merged, pixel-diff zero)",
    ),
    (
        "poteto-mode",
        "the result you see, and its verification.",
        "the result you see, and its verification. In Thoven, each section becomes a Linear sub-issue of the parent (the **prompt-generator** skill).",
    ),
    (
        "poteto-mode",
        "4. Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked. Each live box drives the real surface with a concrete scenario and a pass predicate. The perf box names the metric, the probe, the trunk baseline measured first, and the number that fails. A PR that changes an interaction waits for the operator's review before merge.",
        "4. Each PR's verification names the proof that fits it, for each journey it reaches (the **check-build** skill): a walk on the real surface with a pass predicate for UI, a request and its response body for an API, a test at the seam for a core mechanism. A PR that claims a number adds the metric, the probe, the trunk baseline measured first, and the number that fails.",
    ),
    (
        "poteto-mode",
        "4. Mid-run discoveries that support the goal are yours. Address broken skills, related bugs, flaky verifiers, review noise, tooling failures, orphaned follow-ups, and fixable drift yourself via poteto-mode. Put out-of-band fixes in their own PR. Do not park reversible work for the human or use `AskQuestion`. Surface only irreversible actions, genuine product or preference calls no experiment can settle, or a real dead end. Keep the predicate as the main drive, and return to it after each side fix.\n",
        "4. Fix what blocks the predicate. Anything else you find (a broken skill, a related bug, a flaky verifier, drift) is a Noticed line in the reply, never fixed in this run (Thoven law, \"Stay on the outcome\"). Do not park reversible work on the predicate for the human or use `AskQuestion`. Surface only irreversible actions, product calls no experiment can settle, or a real dead end.\n",
    ),
    (
        "poteto-mode",
        "2. Throughput checkpoint stays one line: `throughput checkpoint: n/a, read-only investigation`.\n3. Produce the output (Overview / Key Concepts / How It Works / Where Things Live / Gotchas), or a recommendation with a tradeoffs table if the request is a decision between alternatives.\n4. Apply the **unslop** skill to the reply.",
        "2. Produce the output (Overview / Key Concepts / How It Works / Where Things Live / Gotchas), or a recommendation with a tradeoffs table if the request is a decision between alternatives.\n3. Apply the **unslop** skill to the reply.",
    ),
]

# Routers whose named skills must stay model-invocable. Each entry is a skill
# whose own text is the source of truth for what it routes to.
ROUTERS = ["poteto-mode"]

# Skills invoked directly and often enough that the model should be able to
# reach them without being asked. Everything not listed and not named by a
# router stays blocked, which is what keeps the always-loaded description list
# small. The list is a plain file so it can be edited without touching code.
ALWAYS_INVOCABLE_FILE = Path.home() / ".claude" / "skills-invocable.txt"

# Trees part E blocks in. ~/.claude/skills mostly symlinks into ~/.agents/skills,
# so the two must agree. Codex visibility is managed by apply-skill-visibility.sh.
BLOCK_DIRS = [
    Path.home() / ".agents" / "skills",
    Path.home() / ".claude" / "skills",
]

# Whole-file local rewrites. A string patch cannot restore a skill that was
# rewritten end to end, and `npx skills update` overwrites the file wholesale.
# Each <slug>.SKILL.md here replaces that skill's SKILL.md in every tree
# whenever upstream's copy comes back.
OVERRIDE_DIR = Path.home() / ".claude" / "skill-overrides"


def without_block_flag(text):
    """The text with disable-model-invocation dropped from its frontmatter.

    Parts C and E own that flag, so an override that differs from the installed
    copy only by it is already applied. Comparing raw text rewrote and re-blocked
    every blocked override at each session start.
    """
    if not text.startswith("---"):
        return text
    end = text.find("\n---", 3)
    if end == -1:
        return text
    return BLOCK_LINE.sub("", text[: end + 1]) + text[end + 1 :]


def apply_overrides(skills):
    restored = []
    if not OVERRIDE_DIR.is_dir():
        return restored
    for src in sorted(OVERRIDE_DIR.glob("*.SKILL.md")):
        slug = src.name[: -len(".SKILL.md")]
        dest = skills / slug / "SKILL.md"
        if not dest.is_file():
            continue
        want = src.read_text(encoding="utf-8")
        if without_block_flag(dest.read_text(encoding="utf-8")) == without_block_flag(want):
            continue
        dest.write_text(want, encoding="utf-8")
        restored.append(slug)
    return restored


def always_invocable():
    """Names Andres curates by hand. One per line, # for comments."""
    if not ALWAYS_INVOCABLE_FILE.is_file():
        return set()
    return {
        line.strip()
        for line in ALWAYS_INVOCABLE_FILE.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }

# Names a router points at that are another harness's built-ins, not skills.
# Reporting these every session would be noise, so they are excluded from part D.
KNOWN_EXTERNAL = {"goal", "loop", "create-skill"}

# Router prose mentions these skills, but Claude Code never auto-invokes them
# (setup-pstack is forbidden in Claude Code; show-me-your-work is superseded by
# board threads). Exclude them from Part C auto-unblocking so Part E keeps them
# user-invocable only.
SKIP_AUTO_UNBLOCK = {"setup-pstack", "show-me-your-work"}

# `**name** skill`, `the **name** skill`, `/name`, and bare `principle-*`.
ROUTE_PATTERNS = [
    re.compile(r"\*\*([a-z][a-z0-9-]{2,})\*\*\s+skill"),
    re.compile(r"`/([a-z][a-z0-9-]{2,})`"),
    re.compile(r"\b(principle-[a-z-]+)\b"),
]

BLOCK_LINE = re.compile(r"^disable-model-invocation:[ \t]*true[ \t]*\r?\n", re.M)


def router_files(skill_dir):
    """SKILL.md and worker.md, plus the playbooks and references beside them."""
    files = [skill_dir / "SKILL.md", skill_dir / "worker.md"]
    for sub in ("playbooks", "references"):
        files.extend(sorted((skill_dir / sub).glob("*.md")))
    return [f for f in files if f.is_file()]


def normalize_names(skills):
    changed, failed = [], []
    for skill_md in sorted(skills.glob("*/SKILL.md")):
        slug = skill_md.parent.name
        if not KEBAB.match(slug):
            continue
        try:
            text = skill_md.read_text(encoding="utf-8")
        except OSError as err:
            failed.append(f"{slug}: {err}")
            continue
        match = re.search(r"^name:[ \t]*(.+?)[ \t]*$", text, re.M)
        if not match or KEBAB.match(match.group(1)):
            continue
        patched = text[: match.start()] + f"name: {slug}" + text[match.end() :]
        try:
            skill_md.write_text(patched, encoding="utf-8")
        except OSError as err:
            failed.append(f"{slug}: {err}")
            continue
        changed.append(f"{slug}: name {match.group(1)!r} -> {slug!r}")
    return changed, failed


def apply_patches(skills):
    changed, stale = [], []
    for slug, old, new in PATCHES:
        skill_dir = skills / slug
        if not skill_dir.is_dir():
            continue
        targets = router_files(skill_dir)
        if any(new in f.read_text(encoding="utf-8") for f in targets):
            continue
        hits = [f for f in targets if old in f.read_text(encoding="utf-8")]
        if not hits:
            stale.append(f"{slug}: neither old nor new text present -> {old[:60]}...")
            continue
        for f in hits:
            f.write_text(f.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
            changed.append(f"{slug}/{f.name}: {old[:46]}... -> patched")
    return changed, stale


def routed_names(trees):
    """Every skill name the routers point at, read from the routers themselves.

    Computed once across all trees and applied to all of them, so a harness
    whose tree has no copy of the router still gets the leaf skills unblocked.
    """
    names = always_invocable()
    for skills, router in ((s, r) for s in trees for r in ROUTERS):
        skill_dir = skills / router
        if not skill_dir.is_dir():
            continue
        names.add(router)
        for f in router_files(skill_dir):
            text = f.read_text(encoding="utf-8")
            for pattern in ROUTE_PATTERNS:
                names.update(pattern.findall(text))
    return names - SKIP_AUTO_UNBLOCK


def ensure_model_invocable(skills, names):
    """Clear disable-model-invocation on the named skills. Frontmatter only."""
    unblocked = []
    for name in sorted(names):
        skill_md = skills / name / "SKILL.md"
        if not skill_md.is_file():
            continue
        text = skill_md.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        end = text.find("\n---", 3)
        if end == -1:
            continue
        head, body = text[: end + 1], text[end + 1 :]
        patched = BLOCK_LINE.sub("", head)
        if patched == head:
            continue
        skill_md.write_text(patched + body, encoding="utf-8")
        unblocked.append(name)
    return unblocked


def ensure_blocked(skills, names, curated):
    """Add disable-model-invocation to every skill not in names. Frontmatter only.

    Refuses (blocks nothing) when the curated list is empty, so a missing
    skills-invocable.txt can never silence every skill on the machine.
    """
    if not curated:
        return []
    blocked = []
    for skill_md in sorted(skills.glob("*/SKILL.md")):
        if skill_md.parent.name in names:
            continue
        text = skill_md.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        end = text.find("\n---", 3)
        if end == -1:
            continue
        head, body = text[: end + 1], text[end + 1 :]
        if BLOCK_LINE.search(head):
            continue
        skill_md.write_text(head + "disable-model-invocation: true\n" + body, encoding="utf-8")
        blocked.append(skill_md.parent.name)
    return blocked


def check_resolution(skills, names):
    """A routed name with no skill directory is a dead reference."""
    return [
        n
        for n in sorted(names)
        if n not in KNOWN_EXTERNAL and not (skills / n / "SKILL.md").is_file()
    ]


def main():
    renamed, failed, patched, stale, unblocked, dead, overridden = [], [], [], [], [], [], []
    blocked = {}
    trees = [d for d in SKILL_DIRS if d.is_dir()]
    names = routed_names(trees)
    curated = always_invocable()
    for skills in trees:
        tag = f"{skills.parent.name}/{skills.name}"
        r, f = normalize_names(skills)
        p, s = apply_patches(skills)
        o = apply_overrides(skills)
        u = ensure_model_invocable(skills, names)
        if skills in BLOCK_DIRS:
            b = ensure_blocked(skills, names, curated)
            if b:
                blocked[tag] = b
        renamed += [f"{tag}: {x}" for x in r]
        failed += [f"{tag}: {x}" for x in f]
        patched += [f"{tag}: {x}" for x in p]
        stale += [f"{tag}: {x}" for x in s]
        unblocked += [f"{tag}: {x}" for x in u]
        overridden += [f"{tag}: {x}" for x in o]
        if skills.parent.name == ".claude":
            dead = check_resolution(skills, names)

    if renamed or patched or unblocked or overridden or failed or stale or blocked:
        print("Skill patches re-applied (upstream had reverted them):")
        for line in renamed + patched:
            print(f"  fixed      {line}")
        for line in unblocked:
            print(f"  unblocked  {line}")
        for line in overridden:
            print(f"  restored   {line} (local rewrite, upstream had replaced it)")
        for tag, names_blocked in blocked.items():
            print(f"  blocked    {len(names_blocked)} skills in {tag} (not in skills-invocable.txt or routed)")
        for line in failed + stale:
            print(f"  STALE      {line}")
        if stale:
            print("  -> a STALE patch means upstream rewrote that line; re-author it in")
            print("     ~/.claude/hooks/reapply-skill-patches.py")
    if dead:
        print(f"Routed skills that do not exist ({len(dead)}): {', '.join(dead)}")
        print("  -> a router points at these; either upstream renamed them or they")
        print("     are another harness's built-ins. Patch the router or ignore.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
