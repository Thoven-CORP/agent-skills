# Workflow blocks

A block is a reusable workflow for one kind of ticket. At ticket cut, orchestrate classifies the ticket, copies the matching blocks' steps into the ticket's Workflow section, and adds moments from the [skill index](skill-index.md). prompt-generator then rewrites each step's why and done lines to the ticket.

## Classify

Answer five questions for the ticket. The Class line writes the answers in this order, joined by ` · `, with the surfaces and signals as lists: `Class: build · component, motion · wide · settled · state`.

| Question | Answers | Effect |
| -- | -- | -- |
| Kind | build, fix, design, audit, review, refactor, research, docs | One answer. Picks the core block. |
| Surface | component, screen, motion, copy, art, frontend data, backend, both repos | One or more. Adds blocks and moments. |
| Size | narrow, wide, large | One answer. See Modifiers. |
| Decision | settled, open paths, contested, measurable | One answer. See Modifiers. |
| Signal | frame, state, risk | None or more. Adds blocks. |

The signals: frame when a design frame exists for the screen; state when the work writes a status or moves two or more flags for one flow; risk when it touches a shared model, money, auth, data or a migration.

A block holds when each clause of its When line holds: the question it names takes one of the answers listed. A question the When line leaves out takes any answer. `scripts/workflow-blocks.py match "<Class line>"` prints the blocks that hold. Kind docs and kind review hold only the ship block, so the builder's steps for docs come from the index's Write rows. When no builder block holds, compose the steps from the index.

## Composing steps

When two or more blocks hold, merge their steps into one list. Done when `scripts/workflow-blocks.py check` passes on it.

- Each skill leads one step. A skill two blocks share, or a modifier repeats, keeps one step.
- Order the list by the moment each skill fires (the index's Fires at column): first what reads or plans before the first edit (/architect, /api-design, /codebase-design, /compose-screen, /thoven-designer, /state-brief, /blast-radius, /interrogate), then the build, then what checks the built work before DONE. Within a moment, keep the order the blocks are listed here.
- The plain build steps become one step.
- Quality passes are not steps (below).
- Steps from a block that runs in main go under Main steps, after the Checks. The brief leaves Main steps out, so the builder never loads them; main runs them after the builder's REPORT.

## Blocks

Each step names its skill with a leading slash, then why it runs and when it is done. A step with no slash is plain work and ends on a done line too. **Runs** says who runs the steps: the builder, or main under Main steps. The gates run on this file: `scripts/check-skill-routes.sh --workflow skills/dev/orchestrate/references/workflow-blocks.md` and `scripts/workflow-blocks.py check`.

### component-end-to-end

- **When:** kind build · surface component · decision settled.
- **Runs:** builder.

1. /thoven-designer: why the component fits the page that holds it, done when the report names that page and what on it stays. A page nobody has settled goes to /compose-screen first.
2. /building-components: why the API composes and every state is reachable, done when every state renders in the lab.
3. /animate: why a moving part gets one motion decision, done when duration, easing and reduced motion are set. Skip when nothing moves.
4. /better-accessibility: why a keyboard and a screen reader reach every control, done when the keyboard path completes the task.

### screen-from-frame

- **When:** kind build · surface screen.
- **Runs:** builder.

1. /compose-screen: why the page is designed before its parts are named, done when the report shows the grey page and what leads it. Skip when the brief carries a picked frame or grey page.
2. /build-design: why a new screen is built from its frame under the law's "Authority", done when each frame region renders in code. Skip when no frame exists.
3. /state-machine: why every state is seen once, done when the switcher shows every state. Skip under four reachable states.
4. /qa-design: why the built screen is judged by eye against its frame under the law's "Authority", done when each lens has a verdict.

### design-exploration

- **When:** kind design · decision open paths.
- **Runs:** builder.

1. /design-research: why the options start from how other products solve it, done when the board holds references for each path.
2. /explain-interface: why a reference worth copying is understood before it is copied, done when its stack or effect layers are written down. Skip when no reference is a live site.
3. /prototype: why a surface with open direction needs divergent versions side by side, done when the picker shows the versions. Use /variant instead when one component differs on one axis.

### motion-pass

- **When:** surface motion.
- **Runs:** builder.

1. Identify where motion helps on the surface, done when the surface's candidates are listed. Skip when the ticket names the motion.
2. /animate: why each motion is designed from whether it should move to how it exits, done when duration, easing and reduced motion are set. Use /transitions-dev instead for a small CSS transition.
3. /review-animations: why motion is judged against a craft bar, done when every changed motion file has a verdict.

### bug-fix

- **When:** kind fix.
- **Runs:** builder.

1. /debug: why the fix lands at the cause, done when the module and the cause are named in the report. Use /diagnosing-bugs instead when no loop goes red on the bug yet; escalate to /first-principles if blocked by an apparent tool, API or library limit instead of adding a workaround.
2. /write-tests: why the bug stays fixed, done when a test fails without the fix and passes with it.
3. /check-build: why the fix is proven for each role that hit the bug, done when each journey's proof shows the outcome at the head SHA.

### stateful-flow

- **When:** signal state.
- **Runs:** builder.

1. /state-brief: why the machine is designed before it is built, done when the transition table and invariants are in the report.
2. Build the flow from that table, done when each transition in the table has the code that makes it.
3. /state-audit: why built state logic is checked for flag soup and missing recovery, done when the rating and every Low finding are in the report.

### structural-refactor

- **When:** kind refactor · size wide.
- **Runs:** builder.

1. /api-design: why the six lenses check real call sites and module boundaries before code moves, done when the target call-site shapes and encapsulation seams are written down.
2. /architect: why the new shape is sketched before the move, done when each piece of state has one owner and the types and signatures are written down.
3. Refactor to that shape, done when the old seams have no callers left.

### risky-change

- **When:** signal risk.
- **Runs:** builder.

1. /blast-radius: why what the change breaks elsewhere is found before it ships, done when the one fact it is safe because of is proven by a run.
2. Build the change, done when the diff touches only what the proven fact covers.
3. /thermos: why a risky diff gets both audits, done when every finding is fixed or answered.

### surface-audit

- **When:** kind audit · surface screen or component.
- **Runs:** builder.

1. /break-ui: why worst-case data shows what the happy path hides, done when long, empty, huge and non-Latin data have each been rendered.
2. /interface-craft: why a second critique finds what the first missed, done when its critique is in the report.
3. /improve-animations: why existing motion is audited, done when the plan lists each motion fix. Skip when nothing moves.

### path-choice

- **When:** decision measurable.
- **Runs:** main.

1. /benchmark-checklist: why the measure is set before the candidates race, done when the claim, the baseline and a repeatable measure are written.
2. /arena: why competing candidates race and the best parts are grafted, done when one winner is chosen and its number is reported against the baseline.

### research

- **When:** kind research.
- **Runs:** main.

1. /in-your-own-words: why the question is restated before the search, done when the goal and the answer's shape are written.
2. Run a cited multi-source search, done when every claim carries a source.
3. /visual-artifacts: why Andres reads a page, done when the findings are on one page that leads with a picture.

### ship

- **When:** kind build, fix, refactor, docs or review.
- **Runs:** main.

1. /check-build: why the build is checked before review, done when the checks the diff reaches pass at the head SHA.
2. /review-change: why one review of the final diff runs before merge, done when every finding is fixed or answered.
3. /start-staging: why QA needs the change on staging, done when staging runs the commits. Skip when no user-facing change needs QA.
4. /qa-product: why the change is walked as its users, done when each journey has a verdict. Skip with step 3.
5. /publish: why the change reaches production, done when the SHA runs where intended. Skip when the ticket does not deploy.
6. /babysit-pr: why the PR is watched to merge, done when the PR is merged.

## Quality passes

A block holds the steps its outcome needs, not every quality pass. /deslop runs in every fix round (dispatch-work `references/review.md`). /simplify, /interface-review and an architecture pass (/thermo-nuclear-code-quality-review) are a menu the builder's report offers (dispatch-work `references/brief.md`, REPORT), and main or Andres picks from it.

## Modifiers

- **Size narrow:** the Principles line only, no extra step.
- **Size wide:** /architect first, before any block's steps, done when each piece of state has one owner (`~/thoven/agent-skills/enforcement/rules/architecture-judgment.md`).
- **Size large:** split the work into sub-issues of the parent with [design-a-workflow.md](design-a-workflow.md), each with its own Workflow. A sub-issue that still spans more than one surface runs /poteto-mode as its first step, done when its playbook is picked. This is the one rule for /poteto-mode in a Workflow.
- **Decision open paths:** /prototype, or /variant for one component on one axis.
- **Decision contested:** /interrogate before the build.
- **Decision measurable:** the path-choice block.

## Moments

A moment joins the steps at the point a surface needs it, from the index's Fires at column. Copy joins /thoven-branding before the text is written. Art joins /thoven-art before an image is placed. A phone-facing screen joins /mobile-native.
