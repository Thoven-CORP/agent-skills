# Skill index

The one list of routed Thoven skills, grouped by where they sit in a feature's life. A skill not in this file is either kept for Andres to call by name or cut, and no route names it.

- **Job** is what the skill does. **Use for** is when to reach for it. **Not for** names the sibling that owns the nearby job.
- **Fires at** is the build moment a builder loads the skill at, without being asked. A builder reads this column at the start of a build and loads each skill at its moment; when the Skill tool refuses one, it reads that skill's `SKILL.md` in full.
- Every skill carries a leading slash, so `scripts/check-skill-routes.sh` can check it resolves and that `evals/schemas/orchestrate-*.json` lists the same skills.

## Run: the session, dispatch and records

| Skill | Job | Use for | Not for | Fires at |
| -- | -- | -- | -- | -- |
| `/andres-mode` | Set the main session's working style | The start of every Thoven main session, and any session about Andres's own agent workflow. | A builder or subagent, which works from its brief and `~/.claude/skills/poteto-mode/worker.md`. | Session start, in main only. |
| `/dispatch-work` | Hand a ticket to a builder and bring it back reviewed | Writing a builder's brief, answering its question, reviewing, merging and closing its work. | Writing the prompt text itself (`/prompt-generator`). |  |
| `/orchestrate` | Name the skill or workflow a request needs | An ambiguous request, "which skill", or work no skill fits: a large migration, an ambitious multi-part change, work Andres reviews after stepping away ("figure it out"). | A request that names its skill, or a skill already running. |  |
| `/prompt-generator` | Write or improve a prompt for an agent | Turning a task into a prompt with its skills, checklist and definition of done; improving a pasted prompt. | Handing the ticket to a builder (`/dispatch-work`). |  |
| `/poteto-mode` | Run a large build through pstack playbooks and principles | A large or multi-surface feature, bug fix or refactor worked to a playbook. | Andres's main-session style (`/andres-mode`). |  |
| `/swarm` | Fan out parallel workers and return one report | Parallel coverage, races, gauntlets, exploration, checks split across workers or remote checkouts, "verify both repos". | Competing attempts at one artifact (`/arena`). |  |
| `/workspace` | Keep a Linear Project's records current | A mid-session ruling, the end of a grill, Project docs, status or updates, where work stands, capturing or closing work. | Setting up a new Project (`/linear-project`). |  |
| `/linear-project` | Set up or reshape a Linear Project | A new Project, or a change to a Project's brief, approach or sources of truth. | Day-to-day status and records (`/workspace`). |  |
| `/in-your-own-words` | Restate the goal before acting | A vague request, and the first step of a dispatch. | A request whose goal and done are already stated. | First step of a dispatch or a vague request. |
| `/writing-for-agents` | Write documents agents read | Creating or editing a skill, an `AGENTS.md` or a `CLAUDE.md`. | Docs for people (`/technical-writing`). | Before any skill edit. |
| `/thoven-reflect` | Turn session evidence into skill fixes | Weekly reflection, a named skill's misses, repeated agent mistakes, a bug that slipped past QA. | A skill fix you already know (`/writing-for-agents`). | After a ticket merges. |

## Shape: what to build and for whom

| Skill | Job | Use for | Not for | Fires at |
| -- | -- | -- | -- | -- |
| `/product-fundamentals` | Hold altitude in a product brainstorm or grill | Brainstorming or grilling a feature, journey or flow; what matters most; where a feature slots in; prioritising ideas and what to build next. | Grilling a written plan against the repo (`/grill-with-docs`). |  |
| `/edtech-learning-science` | Check a feature against learning science | Practice tools, student-side features, gamification, pedagogical soundness. | Product priority calls (`/product-fundamentals`). |  |
| `/journey-map` | Write the persona journeys for a QA walk | Picking the personas a change reaches, each one's journeys, and the seed each needs. | The walk itself (`/qa-product`). | Before a `/qa-product` walk. |
| `/product-map` | Show a feature as its users see it | Reading or refreshing the Paper map of every audience's real screens and journeys. | Persona journeys for one change (`/journey-map`). |  |
| `/grill-with-docs` | Grill a plan or design against the repo | An issue with a Writes to: line, "grill", or a feature with three or more concerns before build. | Product altitude (`/product-fundamentals`); type shapes (`/architect`). | Before build, when the issue has a Writes to: line. |
| `/design-research` | Build a reference board from outside products | How other apps do a screen, flow, layout or asset; a partner's visual style; Mobbin and site screenshots from any industry. | How one site or effect was built (`/explain-interface`). |  |
| `/research` | Cited multi-source web research | Comparisons, market analysis, current events, any question that needs sources. | UI references (`/design-research`); questions about our own code (`/how`, `/why`). |  |

## Plan: the shape of the code and the work

| Skill | Job | Use for | Not for | Fires at |
| -- | -- | -- | -- | -- |
| `/architect` | Sketch types, signatures and modules before code | Work that crosses a function boundary or more than one surface, where code first would lock in the wrong shape. | Domain terms (`/domain-modeling`); one module's depth and seams (`/codebase-design`). |  |
| `/codebase-design` | Design deep modules and their seams | A module's interface, where a seam goes, making code testable or easy for an agent to navigate. | A whole feature's types and modules (`/architect`). |  |
| `/domain-modeling` | Sharpen the domain's terms | Naming or challenging terms against `CONTEXT-MAP.md` and the glossary; recording an ADR. | Code structure (`/codebase-design`). |  |
| `/state-brief` | Design a stateful flow as a state machine | A flow with three or more states a person can tell apart, one a job, webhook, timer or another person can move, or a status column change. | Auditing built state code (`/state-audit`); one component's visual states (`/state-machine`). | Before the first edit, when the ticket adds or changes a flow that passes state-brief's gate and the Project's Architecture document holds no machine for it. The transition table and invariants ride in the REPORT. |
| `/arena` | Race several candidates and graft the best | One non-trivial artifact with real competing paths, best when the result is measurable on several levers. | Splitting independent work (`/swarm`). |  |
| `/interrogate` | Have adversaries try to break a design or change | A contested design, spec or architecture document; "challenge this", "tear this apart". | The one review of a final diff (`/review-change`). |  |
| `/to-tickets` | Cut a plan into tracer-bullet tickets | A settled plan, spec or conversation that becomes tickets with blocking edges. | A builder's own steps on one ticket (`/writing-plans`). |  |
| `/writing-plans` | Plan a builder's steps on one ticket | A multi-step task with a spec, before touching code, as a scratch plan. | Cutting work into tickets (`/to-tickets`). |  |

## Design: direction, options, art and voice

| Skill | Job | Use for | Not for | Fires at |
| -- | -- | -- | -- | -- |
| `/thoven-designer` | Design and check a Thoven surface against the system | Designing or brainstorming in Paper; finding the shared component or token; critiquing a surface; comparing a build with its frame. | Building the screen in code from a frame (`/build-design`). | Before the first edit to a component or a design value: find the shared component and its call sites in the generated `design/components.md`, `design/tokens.md` and `design/blocks.md`, and build on a `current` row. After a component, token module or block changes, run `pnpm run design:catalogue`. |
| `/prototype` | Build divergent versions of a surface behind a picker | A surface whose direction is still open. | Variants of one component on one axis (`/variant`). |  |
| `/variant` | Iterate on variants of a component in its page | Three variants of the component being built, differing on one axis: motion, colour, type, layout or structure. | Whole-surface directions (`/prototype`). |  |
| `/explain-interface` | Explain how a site or effect was built | A live URL or screenshot, ours or another product's: its stack, or the layers behind one effect. | Collecting references across products (`/design-research`). |  |
| `/thoven-art` | Reuse, make and check Thoven art | Planning or placing stickers, stamps, instruments, icons, marks, frames, photos or Thovie; before generating any image. | Palette work (`/better-colors`). | Placing a sticker, stamp, instrument, icon or hand-drawn mark. |
| `/thoven-branding` | Write or review copy in Thoven's voice | Emails, parent notices, in-app and component text, buttons, headlines, public pages, ads and social posts; labels, errors and empty states. | Docs and PR text (`/technical-writing`); AI tells in internal prose (`/unslop`). | Before writing customer-facing copy. |

## Build: screens, components and craft

| Skill | Job | Use for | Not for | Fires at |
| -- | -- | -- | -- | -- |
| `/build-design` | Build a screen from a design frame | A Paper or Figma frame, or a design image, built in code to match. | Designing the frame (`/thoven-designer`). | Building a screen from a Paper, board or Figma frame. |
| `/building-components` | Build a composable, accessible component | A component the system lacks, or a change to one: API, variants, composition, tokens, accessibility; whether to split one. | Picking a library (`/pick-ui-library`); a whole screen (`/build-design`). | Building a component the system does not have, or changing one. |
| `/pick-ui-library` | Pick the library for a frontend need | Primitives (base-ui), toasts, drawers, command menus, OTP, charts, virtualization, drag and drop, state, styling. | Building the component (`/building-components`). |  |
| `/state-machine` | Render every state of a component with a switcher | Working on each state of one component. | A flow's states (`/state-brief`); worst-case data (`/break-ui`). | A component with four or more reachable states, before DONE. The switcher URL rides in the REPORT so Andres can flip every state; the route stays uncommitted and is deleted once he has looked. |
| `/vercel-react-best-practices` | Apply React and Next performance rules | Writing, reviewing or refactoring React or Next code: waterfalls, bundle size, server and client fetching, re-renders. | Page and route transitions (`/vercel-react-view-transitions`). | Before the first React or Next.js implementation edit. |
| `/vercel-react-view-transitions` | Animate page and route changes with View Transitions | Heavy page transitions, route changes, shared elements, list reorder. | Small CSS transitions (`/transitions-dev`). |  |
| `/emil-design-eng` | Apply Emil Kowalski's polish rules as a second lens | A component's interactions and polish when no narrower skill fits: press and hover, popover origin, tooltip timing, drag. | The main interface review (`/interface-review`). |  |
| `/better-layout` | Set grouping, alignment and responsive structure | A layout that must hold when resized, translated or mirrored. | Surface details such as radius and shadows (`/better-ui`). |  |
| `/better-colors` | Build and check colour systems | Palettes, semantic tokens, contrast; widening the palette for heavily designed components and art while keeping the Thoven feel. | Choosing a token that already exists (`/thoven-designer`). |  |
| `/better-accessibility` | Review and fix accessibility against WCAG 2.2 | Keyboard, focus, ARIA, accessible names, forms, screen-reader announcements, zoom. | A component's API and composition (`/building-components`). | Before implementing keyboard, focus, forms or interactive controls. |
| `/better-ui` | Polish surfaces and icons with exact values | Border radius, optical alignment, shadows, icon states, hit areas. | Layout structure (`/better-layout`). | A screen is built. |
| `/mobile-native` | Make the web app feel native on a phone | Sticky hover, tap flash, the 100vh bug, zooming inputs, safe areas, touch targets, breakpoints, overflow at 320px. | Desktop layout (`/better-layout`). | A screen a phone reaches, for what the phone frame does not show. |

## Motion

| Skill | Job | Use for | Not for | Fires at |
| -- | -- | -- | -- | -- |
| `/find-animation-opportunities` | Find where motion would help | "What could be animated here?", motion brainstorms and audits of a surface. | Fixing motion that exists (`/improve-animations`). |  |
| `/animation-vocabulary` | Name a motion effect | "What's it called when...", the exact word to prompt an agent or designer with. | Building the effect (`/animate`). |  |
| `/interface-craft` | Storyboard, tune and critique animated interfaces | Stage-sequenced animation, live tuning panels and timelines, a second-opinion critique of a finished component, prototype or frame. | One animation from scratch (`/animate`). | With `/animate`, when the animation sequences stages or needs live tuning. |
| `/animate` | Build an animation from scratch | Animating something, adding motion or a transition, from whether it should move to how it exits. | Reviewing a motion diff (`/review-animations`). | Before building an animation. |
| `/transitions-dev` | Apply a ready CSS transition | Small transitions where we lack a primitive: dropdowns, modals, toasts, tabs, icon and text swaps. | Page transitions (`/vercel-react-view-transitions`). | Before implementing a CSS transition. |
| `/review-animations` | Review motion code against a craft bar | A diff that adds or changes motion. | A codebase-wide motion plan (`/improve-animations`). | Motion is built, before reporting it complete: review the changed motion files. |
| `/improve-animations` | Audit a codebase's motion and plan fixes | "Improve the animations", motion work wider than one review, motion bugs. | One motion diff (`/review-animations`). |  |

## Verify: checks, proof, QA, debugging

| Skill | Job | Use for | Not for | Fires at |
| -- | -- | -- | -- | -- |
| `/check-build` | Run the builder's checks | The narrowest check, lint and type-check on touched files, and the tests a commit reaches, before saying done. | Proving one claim with before and after (`/prove-claim`). | After each commit, before DONE. |
| `/write-tests` | Decide, write or prune tests | Writing, changing, auditing or deleting a test; a test-first change; tests that keep failing in CI. | Running the checks (`/check-build`). | Writing, changing or auditing a test, or a test-first change. |
| `/run-on-mini` | Run heavy checks on the Mac mini | A test, build, browser check or `bin/verify` the Bash guard routes off the laptop. | Checks the laptop runs (`/check-build`). | A heavy run the Bash guard refuses. |
| `/benchmark-checklist` | Vet a measurement before reporting it | A benchmark, a speedup or regression, an eval result, including evals for prompts. | A claim with no number in it (`/prove-claim`). |  |
| `/blast-radius` | Find and prove what a change breaks elsewhere | "What could this break", a small diff you don't trust, retiring a flag, declining a root-cause fix that touches a shared model. | Reviewing the diff itself (`/review-change`). | Before changing shared behaviour, an interface or a contract. |
| `/prove-claim` | Prove or disprove one claim with evidence | "Verify", "show the evidence", a before-and-after repro, a UI, API, performance or memory claim. | The builder's routine checks (`/check-build`). |  |
| `/break-ui` | Break UI with worst-case data | Stress-testing a component or screen with long, missing, huge, empty, non-Latin or production-shaped data. | Every designed state (`/state-machine`). |  |
| `/qa-design` | Read a built screen by eye | A built or changed surface, judged against `DESIGN.md` one lens at a time. | Walking user journeys (`/qa-product`). |  |
| `/qa-product` | Walk a change as real users | Before a parent issue lands, reproducing a production report, smoking production after a promote. | A design read (`/qa-design`). | Before a parent issue lands. It calls `/start-staging` before a publish. |
| `/state-audit` | Audit built state logic for robustness | Flag soup, transitions hidden in effects or conditionals, missing recovery, timeouts or back-pressure; a flow that keeps breaking in new ways. | Designing the flow (`/state-brief`). | Before DONE, when the ticket ran `/state-brief` or its diff adds or changes a status write, a reducer, or two or more flags for one flow. Its rating and every Low finding ride in the REPORT. |
| `/debug` | Diagnose a Thoven bug and fix it at its cause | Something in Thoven is broken, throwing, failing or slow. | A hard bug or regression outside Thoven's known patterns (`/diagnosing-bugs`). |  |
| `/diagnosing-bugs` | Diagnose a hard bug through a tight loop | A hard bug or performance regression anywhere, with no loop that goes red on it yet. | A Thoven runtime bug (`/debug`). |  |
| `/why` | Explain why code is the way it is | Design rationale, regressions, postmortems, thresholds, from commits and PRs. | Runtime behaviour (`/how`). |  |
| `/how` | Explain how a subsystem works | A walkthrough before a change, runtime flow, where something should live. | Motivation (`/why`). |  |

## Review: the merge gate and audits

| Skill | Job | Use for | Not for | Fires at |
| -- | -- | -- | -- | -- |
| `/review-change` | Review the final diff once before merge | The one review of a dispatched ticket's final diff, or any PR before auto-merge is armed. | Deep bug or structure audits (`/thermos`). | Once, on the final diff, before merge. |
| `/thermo-nuclear-review` | Audit a diff for bugs, breaking changes and security | A risky diff: auth, money, data, migrations. | Structure and maintainability (`/thermo-nuclear-code-quality-review`). |  |
| `/thermo-nuclear-code-quality-review` | Audit a diff's maintainability strictly | A diff that grows files, adds layers or spreads conditions; big refactors. | Bugs and security (`/thermo-nuclear-review`). |  |
| `/thermos` | Run both thermo audits in parallel | A diff that is big and risky. | A routine diff (`/review-change`). |  |
| `/interface-review` | Review a change for interface regressions | A new screen or a visual diff, across layout, type, colour, accessibility, writing, UI and motion. | A diff that only changes motion (`/review-animations`). |  |
| `/deslop` | Strip AI slop from a diff | Right after generating code, before review: stray comments, defensive try/catch on trusted paths, `any` casts, deep nesting. | Comments alone (`/no-comments`); prose (`/unslop`). |  |
| `/no-comments` | Remove comments that restate the code | A comment pass over a diff or files; a claimed constraint becomes a lint, type or test. | Wider slop (`/deslop`). |  |

## Ship: deploy and the PR

| Skill | Job | Use for | Not for | Fires at |
| -- | -- | -- | -- | -- |
| `/publish` | Deploy, promote or roll back | Publish, deploy, release, hotfix, a commit on staging, a rollback, which SHA runs where. | A timed staging session for QA (`/start-staging`). |  |
| `/start-staging` | Run a timed staging session | Staging with chosen frontend and backend commits; checking, extending or stopping it. | Publishing (`/publish`). | Before a publish, when `/qa-product` needs staging. |
| `/babysit-pr` | Watch a PR through review and CI to merge | Monitoring, watching or babysitting a PR. | One red check to fix now (`/fix-ci`). |  |
| `/fix-ci` | Get failing PR checks green | CI or the merge queue fails on a PR. | Watching a PR end to end (`/babysit-pr`). |  |
| `/verify-board` | Prove board behaviour on a clean machine | A board CLI change, end to end, against the Vercel board in a sandbox. | Posting to a build thread. |  |

## Write: prose and reading pages

| Skill | Job | Use for | Not for | Fires at |
| -- | -- | -- | -- | -- |
| `/unslop` | Cut AI tells from prose | Any prose: replies, docs, PR text, briefs. | Code (`/deslop`). |  |
| `/technical-writing` | Write docs to a layered standard | Docs, RFCs, readmes, PR descriptions, commit messages. | Documents agents read (`/writing-for-agents`); customer copy (`/thoven-branding`). |  |
| `/visual-artifacts` | Build an HTML page for Andres to read | Walkthroughs, explainers, architecture and flow pages, decisions, workbooks, dashboards. | Customer-facing pages (`/thoven-branding`). |  |

## Chains

A chain is worth naming when the order matters and the wrong order wastes work.

| Pattern | Chain |
| -- | -- |
| Idea to shipped feature | `/grill-with-docs` → `/architect` → `/to-tickets` → `/dispatch-work` |
| Bug report | `/debug` → `/check-build` |
| New component | `/thoven-designer` → `/building-components` → `/check-build` |
| New component with motion | `/thoven-designer` → `/building-components` → `/animate` → `/review-animations` → `/check-build` |
| Screen from a frame | `/thoven-designer` → `/build-design` → `/state-machine` → `/check-build` |
| Stateful flow | `/state-brief` → build → `/state-audit` |
| Pre-ship quality pass | `/interface-review` → `/qa-product` → `/publish` |
| Before the PR merges | `/check-build` → `/review-change` once on the final diff |
| Ship | `/check-build` → `/publish` → `/babysit-pr` |
