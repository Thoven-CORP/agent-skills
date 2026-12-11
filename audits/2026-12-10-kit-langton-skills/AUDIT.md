# Evaluation: Kit Langton Skills (`skills.kitlangton.com`) vs. Thoven Agent Skills

Evaluated 2026-12-10 for **THV-2558** against `Thoven-CORP/agent-skills` (`9a08890bd`), `~/.agents/skills`, 21 days of Claude Code transcripts, Codex sessions, and Beacon telemetry.

## How the adopted skills fit Thoven's workflow

```mermaid
flowchart LR
  subgraph Orient["Orient & Decide (Nontechnical Founder Loop)"]
    CU["/catch-up\n3-sec theme-grouped status"] --> DEC["/decisions\n1 call per message + hinge"]
    PRB["/pr-brief\n10-sec PR map + stray-commit check"] --> DEC
    DEC -.->|settle Project ruling| WS["/workspace"]
  end

  subgraph Think["Challenge & Shape (Triad)"]
    FP["/first-principles\nFind real layer + spike + gate"] --> AD["/api-design\n6 lenses + real call sites"]
    AD --> DEC
    FP -.-> ARCH["/architect & /diagnosing-bugs"]
    AD -.-> CD["/codebase-design & /grill-with-docs"]
  end

  subgraph Execute["Parallel Breadth & Structural Deletion"]
    SW["/swarm (upgraded override)\n0:scout -> 1:cheap -> 2:lossless strong -> 3:spikes"]
    SIMP["/simplify\nDelete concepts/state/indirection (40-50% lens)"]
    SW --> AD
    SW --> SIMP
    POT["/poteto-mode"] --> SW
  end
```

## Verdict matrix (all 8 skills)

| # | Kit skill | Priority | Thoven counterpart(s) | 21-day signal (91 sessions, 2,024 human turns) | Verdict | Target in `agent-skills` |
|---|---|---|---|---|---|---|
| I | `swarm` | **P1** | pstack `/swarm` (`enforcement/skill-overrides/swarm.SKILL.md`) | `swarm` used 2× vs. **1,002 Opus + 238 Sonnet** ad-hoc `general-purpose` spawns | **Adopt (upgrade override)** | `enforcement/skill-overrides/swarm.SKILL.md` |
| II | `api-design` | **P1** | Jeffallan `api-designer` (blocked, 0 uses), `/codebase-design` (14×), `/architect` (56×) | 0 uses of `api-designer` (untrusted); 6 architecture/seam asks + 56 `/architect` + 14 `/codebase-design` | **Adopt (replace legacy)** | `skills/dev/api-design/SKILL.md` |
| III | `simplify` | P2 | `/review-change` (65×), `/thermos` (30×), `/deslop` (7×), built-in `/simplify` (0×) | **15 simplification/deletion asks across 9 sessions** despite 122 combined review/deslop runs | **Adopt** | `skills/dev/simplify/SKILL.md` |
| IV | `first-principles` | **P1** | `principle-redesign-from-first-principles` (2×), `principle-attack-the-premise` (0×) | **15 first-principles / premise asks across 12 sessions**; cited in `architecture-judgment.md`, `poteto-mode`, `thoven-designer`, `arena`, `no-comments` | **Adopt** | `skills/dev/first-principles/SKILL.md` |
| V | `decisions` | P2 | `AskUserQuestion` in `/grill-with-docs` (14×) & `/andres-mode` | **32 decision-clarity turns across 18 sessions** + **304 `AskUserQuestion` calls**; repeated voice/mobile friction | **Adopt** | `skills/dev/decisions/SKILL.md` |
| VI | `catch-up` | **P1** | `/ketchup` (25 slash, 0 tool), `/workspace` (108×), `/andres-mode` | **69 status / confusion turns across 27 sessions** (30% of sessions) + 25 manual `/ketchup` calls | **Adopt (alongside `/ketchup`)** | `skills/dev/catch-up/SKILL.md` |
| VII | `pr-brief` | P3 | `mattpocock-skills:pr` (17×), `/file-pr` (9×), `/review-change` (65×) | 1 direct PR-walkthrough ask; fills missing chat-side 10-sec PR brief + stray-commit pre-check | **Adopt** | `skills/dev/pr-brief/SKILL.md` |
| VIII | `effect` | — | None (Next.js 14.2 + TanStack Query + Rails stack) | **0** references in `package.json`, `Gemfile`, or transcripts | **Do not adopt** (harvest 3 principles) | Documented below |

## 1. Evidence base (transcripts & telemetry)

Measured on 2026-12-10 over a 21-day window (2026-11-19 to 2026-12-10):

- **Claude Code transcripts (`~/.claude/projects/**/*.jsonl`):** 91 human-driven main sessions, 2,024 genuine human-typed turns (meta/skill expansions, `<task-notification>`, subagent briefs, and compaction summaries stripped), 304 `AskUserQuestion` tool calls.
- **Beacon local telemetry (`~/.beacon/endpoint/logs/runtime.jsonl*`, 2026-12-10 to 2026-12-11):** 80,494 `claude_code`, 8,297 `codex_desktop`, 137 `cursor`, 8 `codex_cli` events; 308 `Agent` spawns, 697 `subagent.stopped`, 1,810 MCP tool invocations.
- **Codex sessions (`~/.codex/sessions`):** 6 files in the 21-day window.
- **Repo search (`~/thoven/agent-skills`, `~/thoven/frontend/package.json`, `~/thoven/backend/Gemfile`):** verified zero Effect v4 dependencies and counted every first-principles / decision / simplify reference across rules and skills.

| Signal in human-typed turns (21 days) | Matching turns | Sessions (of 91) | Related skill invocations (tool / slash) |
|---|---:|---:|---|
| Catch-up / "where are we" / "confused" | 69 | 27 (30%) | `ketchup` 0 / 25, `workspace` 74 / 34 |
| Decision clarity / "one decision I need to make" | 32 | 18 (20%) | `grill-with-docs` 7 / 7, `AskUserQuestion` 304 calls |
| First-principles / challenge assumption / don't work around | 15 | 12 (13%) | `principle-redesign-from-first-principles` 2 / 0, `principle-attack-the-premise` 0 / 0 |
| Simplify / delete bloat / consolidate | 15 | 9 (10%) | `review-change` 43 / 22, `thermos` 30 / 0, `thermo-nuclear-code-quality-review` 23 / 4, `deslop` 1 / 6, built-in `simplify` 0 / 0 |
| API / seam / codebase architecture | 6 | 5 (5%) | `api-designer` 0 / 0, `architect` 50 / 6, `codebase-design` 14 / 0 |
| Swarm / parallel fan-out | 1 | 1 (1%) | `swarm` 1 / 1 vs. 1,002 Opus + 238 Sonnet `general-purpose` Agent calls |
| PR walkthrough brief | 1 | 1 (1%) | `mattpocock-skills:pr` 17 / 0, `file-pr` 2 / 7 |
| Effect v4 | 0 | 0 (0%) | None |

**Limits.** Beacon telemetry retains ~2 days and redacts prompt text, so multi-week prompt patterns come from Claude Code JSONL transcripts. Keyword regexes undercount voice-dictated phrasing with typos; every example below was verified against filtered human turns.

## 2. Skill-by-skill evaluation

### I. `swarm` — Adopt via `enforcement/skill-overrides/swarm.SKILL.md` (Priority)

- **Overlap:** Pstack's `swarm`, currently overridden at `enforcement/skill-overrides/swarm.SKILL.md` and referenced by `poteto-mode` (`SKILL.md`, `playbooks/autopilot-full.md`), `orchestrate`, and `test_skill_overrides.py`.
- **Comparison:**
  - *Current `swarm`:* flat 1-stage fan-out (Frame → Fan out N workers in one message → Aggregate → Report). All worker dumps land straight in the main context, there is no pre-scout when entering unknown terrain, no mandatory strong-model lossless synthesis pass, and no post-synthesis verification/spike loop. In 21 days it ran only **2×**, while agents spawned **1,002 Opus** vs. **238 Sonnet** `general-purpose` subagents (4.2:1 Opus skew).
  - *Kit's `swarm`:* 4-stage pipeline: **Stage 0** optional pre-scout (3–5 fast scouts → disjoint tracks), **Stage 1** parallel cheap workers across non-overlapping lenses writing raw dumps to disk, **Stage 2** **never-skipped lossless strong synthesis pass** reading every raw worker file without pre-filtering and spot-checking high-impact claims, **Stage 3** optional post-review verification/prototype/profile spikes that feed contradictions back once.
- **Strengths:** Forces the right compute economics (cheap breadth → expensive truth); bans echoing unverified fast-worker numbers/quotes; bans pre-filtering before synthesis so contradictions survive; keeps intermediate dumps off main's context window.
- **Assumptions & requirements:** Written for OpenCode Code Mode (`execute` script with `agent()`/`llm()` and 16/32 concurrency caps). Claude Code has no OpenCode `agent()`/`llm()` runtime, **not a blocker**: Claude Code's `Agent` tool (`subagent_type: "Explore"` for read-only, `"general-purpose"` with `isolation: "worktree"` for writes) writing raw reports to a scratch/artifact directory and passing file paths to one `opus`/`high` synthesis subagent reproduces the exact architecture. Harnesses with Code Mode / workflow runners can run the pipeline inside a single script.
- **Adaptation & `poteto-mode` compatibility:** Upgrade `enforcement/skill-overrides/swarm.SKILL.md` in place so `/swarm` has one canonical definition, `reapply-skill-patches.py` protects it across `npx skills update`, and `test_skill_overrides.py` stays green. Keep `~/.claude/pstack-models.md` model tiers (`swarm workers` `sonnet`/`medium` for Stages 0/1, `opus`/`high` for Stage 2, Difficulty tiers for judgment slices), keep race selection rules (`first pass` / `rank all` / `best-of`), keep dispatched-build `kind=check` board-thread replies + SHA/method discipline, and keep watcher/background-process cleanup.

### II. `api-design` — Adopt as `skills/dev/api-design/SKILL.md` (Priority)

- **Overlap:** Legacy `api-designer` (`Jeffallan/claude-skills`, blocked, 0 uses), `/codebase-design` (14 uses), `/architect` (56 uses).
- **Comparison:**
  - *Current `api-designer`:* generic OpenAPI 3.1 / GraphQL / HATEOAS / RFC 7807 YAML template (`@redocly/cli`, `@stoplight/prism-cli`). Does not fit Thoven's Next.js 14.2 + Rails stack and has zero trust (`0` uses).
  - *`/codebase-design` & `/architect`:* `codebase-design` teaches Ousterhout-style deep-module vocabulary (Module, Interface, Depth, Seam, Adapter); `architect` sketches two candidate shapes and scores them against the Project Architecture's four measures. Neither provides a concrete multi-lens diagnostic rubric or a call-site-first interactive design loop + SHA-pinned codebase audit protocol.
  - *Kit's `api-design`:* six sharp, overlapping lenses — **Single source of truth**, **Functional core, imperative shell**, **Make illegal states unrepresentable (Parse, don't validate)**, **Declarative replace over incremental mutation**, **Orthogonality**, and **Encapsulation** — plus two concrete workflows: (1) **Designing with the user** from real call sites and real data (peeling apart What / Who / When-Where / How before scaffolding) and (2) **Auditing an existing codebase** at a pinned SHA with overlapping fast workers who must try to **disprove** each finding (cap ~6 each), using cross-lens **convergence** to rank signal for a strong-model pass.
- **Strengths:** Every principle has a concrete 10-line before/after example and a falsifiable test (*"if inputs change later, should this value change too?"*, *"change that decision and count callers that must change"*). Fits Thoven's TypeScript frontend and Rails `app/domain` + controller/job shells equally well.
- **Assumptions & requirements:** Examples are TypeScript; codebase audits compose `/swarm` (fast read-only workers + strong verifier). No external CLI required.
- **Adaptation:** Keep 95%+ verbatim with upstream provenance. Add a 1-line Thoven note applying the TypeScript examples to Rails domain/shell boundaries too, and link `/swarm` for codebase audits. Legacy Jeffallan `api-designer` stays unused and can be uninstalled from `~/.agents/skills` when Andres next prunes third-party installs.

### III. `simplify` — Adopt as `skills/dev/simplify/SKILL.md`

- **Overlap:** `/review-change` (65×), `/thermos` (30×), `/thermo-nuclear-code-quality-review` (27×), `/deslop` (7×), Claude Code built-in `/simplify` (0×), `principle-laziness-protocol` (0×), `principle-subtract-before-you-add` (0×).
- **Comparison:**
  - `/review-change` is a read-only merge gate (Standards + Spec).
  - `/thermos` / `/thermo-nuclear-code-quality-review` are read-only harsh audits of a diff; they flag structural smells but do not run a multi-lens deletion pass.
  - `/deslop` is a narrow diff-only surface pass (stray comments, try/catch, `any`, nesting) that explicitly avoids broad structural simplification.
  - Built-in `/simplify` was invoked **0 times** while Andres asked to simplify, consolidate, or delete bloat **15 times across 9 sessions** (e.g., *"Identify what can be simplified"*, *"why do we have so many"*, *"opt in for simplicity"*, *"delete dead test tooling"*).
  - *Kit's `simplify`:* an active deletion pass aimed at **concepts, state, indirection, and work** (not cosmetic line-count golf), composing `/swarm` on big scopes across 6 disjoint lenses — including the **inversion lens** (*"how do we delete 40–50% of this while keeping the exact same behavior?"*) — judged by one lossless strong skeptic pass, reading current files fresh on repeat passes, rejecting complexity-shifting churn, and verifying tests/typechecks after each batch.
- **Strengths:** Crisp 177-word skill that directly answers what Andres keeps asking for by hand; explicitly protects product features (*"removing a feature is a human product call, never a cleanup"*).
- **Assumptions & requirements:** Composes `/swarm` on large scopes; needs fast test/typecheck verification (`/check-build`).
- **Adaptation:** Keep virtually verbatim with upstream provenance; tie verification to Thoven's `/check-build` (`thoven-check`, touched-file lint and type-check).

### IV. `first-principles` — Adopt as `skills/dev/first-principles/SKILL.md` (Priority)

- **Overlap:** `principle-redesign-from-first-principles` (15 lines, 2 tool calls), `principle-attack-the-premise` (14 lines, 0 tool calls), `founder-first-principles-framework` (startup strategy, unrelated).
- **Comparison:**
  - *Current skills:* tiny pstack principle leaves that tell an agent *what to value* ("redesign as if foundational", "test the premise after two failed fixes") but give **no operational investigation workflow** when an agent hits an apparent tool, API, library, framework, or platform ceiling.
  - *Evidence beyond invocation counts:* Andres explicitly pushed for first-principles reasoning **15 times across 12 sessions** in 21 days (e.g., *"Dont start with a tempallate or any fixed layout or ideas /principle-redesign-from-first-principles"*, *"look theought the practice toolkkit and redeign from first principles"*, *"why can't we..."*). The concept already appears in `architecture-judgment.md` ("Friction is a stop sign"), `poteto-mode`, `thoven-designer`, `arena`, and `no-comments` — yet agents lacked an executable playbook to dig past a claimed limitation.
  - *Kit's `first-principles`:* 5-step evidence-driven breakthrough loop: (1) state the limitation as a falsifiable claim + who asserted it, (2) spawn 2–3 fast research subagents (primary sources, prior art, exact `file:line` mechanism), (3) find the seam (wrapper vs. lower layer we control vs. small purpose-built replacement), (4) synthesize a phased plan with a **measurable gate** and a short assumption-killing spike on a strong model, (5) recommend with evidence and build the spike if in-lane.
- **Strengths:** Treats `"can't"` as a hypothesis; explicitly recognizes that agents make small purpose-built replacements cheap; requires a measurable go/no-go gate before committing.
- **Assumptions & requirements:** References `autoresearch` for measure-change-measure loops; spawns 2–3 fast subagents + 1 strong planner.
- **Adaptation:** Keep close to original with upstream provenance; adapt `autoresearch` to Thoven's `/benchmark-checklist` and `/prove-claim`, and route subagents through `~/.claude/pstack-models.md`.

### V. `decisions` — Adopt as `skills/dev/decisions/SKILL.md`

- **Overlap:** `AskUserQuestion` loops in `/grill-with-docs` (14 uses) and `/andres-mode` ("four questions per call at most").
- **Comparison:**
  - *Current workflow:* `AskUserQuestion` fired **304 times** across 91 sessions (3.3/session). Transcripts show repeated friction when agents bundle multiple questions or omit visuals: *"Im ocnfused what is the decisojsn i need to make lmao I cannot see ... like I dont understand what Im making decisons upon here"*, *"show me the one decision I need to make, big enough to see"*, and Andres manually indexing answers across rounds (*"q1) ... q2) ... q3) ... from round 5) q1) ..."*). Andres also frequently dictates by voice and reads updates in Linear / on mobile, where multiple-choice widgets break or add friction.
  - *Kit's `decisions`:* **strictly one decision per message** in plain Markdown, ordered simplest-to-biggest, with a spacious 3-line opener (`*Decision N of M*`, bold plain-English title, `*My pick: **Choice***`), connected prose (no robotic `Today:` / `Proposed:` / `Risk:` form labels), concrete visual of the real problem, explicit **hinge** (*"Only pick B if you need X"*) + **reversibility** (two-way vs. one-way), and no question widgets or trigger boilerplate.
- **Strengths:** Built specifically for fast mental-model building by voice, desktop, or phone. Pairs seamlessly with `/catch-up` and `/pr-brief`.
- **Assumptions & requirements:** Uses Mermaid diagrams and plain Markdown; assumes no widget dependency.
- **Adaptation & coexistence:** Keep close to original with upstream provenance. Clarify two Thoven boundaries: (1) use Mermaid in Linear/Markdown surfaces that render it, and compact ASCII/tables or a `/visual-artifacts` link in terminal chats (`andres-mode`, "Documents default to visual"); (2) keep `/grill-with-docs` for structured pre-build spec-tree grills at the desk, use `/decisions` for open decision walkthroughs after `/catch-up`, architecture/API choices, PR calls, and phone/Linear/voice sessions; record settled Project rulings through `/workspace`.

### VI. `catch-up` — Adopt as `skills/dev/catch-up/SKILL.md` (Priority)

- **Overlap:** `/ketchup` (pstack, `disable-model-invocation: true`: 25 slash calls, 0 model calls), `/workspace` (108 calls), `/andres-mode` ("Where are we" + 8-line status pitfall).
- **Comparison:**
  - *Evidence:* **69 human turns across 27 sessions (30% of all sessions)** asked for status, "where are we", or expressed confusion (*"Dude, what the fuck is going on? ... I'm so confused"*), and `/ketchup` was Andres's **#6 most-used slash command (25×)** — yet agents never auto-invoked `/ketchup` because it is blocked from model invocation and scoped narrowly to "what changed in this chat since your last message, plus every waiting call in one reply".
  - *Kit's `catch-up`:* built for **3-second plain-English orientation** across parallel workers, PRs, and open threads: **theme-grouped (never worker-by-worker)**, **zero internal ledger soup** (no hashes, ticket IDs, heartbeats, `file:line`, model labels), **0–1 inline code tokens per bullet**, **60–120 word budget**, **deltas only**, desktop+phone Markdown hygiene, and clean **handoff to `/decisions`** instead of dumping 15 decisions into the status wall.
- **Strengths:** Separates *orientation* (`/catch-up`) from *deciding* (`/decisions`), which directly fixes the cognitive overload visible in Thoven transcripts.
- **Assumptions & requirements:** Mentions Mermaid diagrams and a "dark-mode page" for big breakdowns.
- **Adaptation:** Keep close to original with upstream provenance. Keep `/ketchup` untouched for in-chat visual deltas with embedded screenshots/videos when Andres types `/ketchup`, keep `/workspace` for Linear record reads/writes, adapt Mermaid to Linear/Markdown (tables/ASCII or `/visual-artifacts` in terminal), and point deep-dive links at `/visual-artifacts`.

### VII. `pr-brief` — Adopt as `skills/dev/pr-brief/SKILL.md`

- **Overlap:** `mattpocock-skills:pr` (17×, writes GitHub PR bodies per `branches-and-prs.md`), `/file-pr` (9×), `/review-change` (65×, merge-gate review).
- **Comparison:**
  - `mattpocock-skills:pr` formats the *GitHub PR body*; `/review-change` runs the *automated 3-axis merge gate*. Neither formats a **10-second single-screen chat brief** for a founder reviewing or deciding on a PR.
  - *Kit's `pr-brief`:* adds three concrete mechanisms we lack today: (1) mandatory **stray-commit pre-check** (`git log --oneline $B..HEAD`) that halts on line 1 if unrelated/already-shipped commits rode along, (2) visual **app-vs-tests size bar** (`app ██░░░░░░░░ tests ████████░░`) so real product-code risk is obvious in 1 second, and (3) separate **Confidence** and **Risk** lines with generic `"tests pass"` boilerplate banned. Also directly completes `/decisions`'s PR-decision branch.
- **Strengths:** Small (446 words), sharp, zero fluff, directly inspects git rather than trusting summaries.
- **Assumptions & requirements:** Uses `git merge-base` / `git diff --numstat` and Mermaid (≤12 nodes).
- **Adaptation:** Keep close to original with upstream provenance; note terminal fallback for Mermaid (`visual-artifacts` or compact ASCII) and clear boundary vs. `mattpocock-skills:pr` (PR description) and `/review-change` (merge gate).

### VIII. `effect` — Do NOT adopt (harvest 3 portable principles)

- **Overlap:** None. Thoven uses Next.js 14.2 + React 18 + TypeScript 5 + TanStack Query 5 (frontend) and Rails/Ruby (backend). Zero `effect` packages in `package.json` or `Gemfile`; 0 mentions in 2,024 human turns.
- **Why reject:** 10 files (~65 KB) of Effect v4-specific API guidance (`Context.Service`, `Layer`, `FiberMap`, `Schema.TaggedError`, `TestClock`). Adopting it adds maintenance drag and risks agents hallucinating Effect patterns in plain TypeScript.
- **Portable principles harvested below** (§5).

## 3. How `first-principles` + `api-design` + `decisions` compose

Looking beyond skill invocation counts, these three skills form one continuous engineering loop that matches how Andres actually steers Thoven:

1. **`/first-principles` challenges the constraint** — prevents agents from accepting a wrapper limit, old template, or workaround ("we can't do X in Paper/Daily/Stripe/Rails") without checking the real layer (`file:line`, primary docs, small custom alternative) and setting a measurable spike gate.
2. **`/api-design` shapes the clean boundary** — once the real layer is known, designs the contract from real call sites using the six lenses (single source of truth, functional core / imperative shell, illegal states unrepresentable, declarative replace, orthogonality, encapsulation) before scaffolding code.
3. **`/decisions` brings the tradeoffs to Andres one call at a time** — translates technical forks into plain English with a pick at the top, concrete example/visual, hinge, and reversibility so a nontechnical founder can rule cleanly by voice, phone, or Linear.

### Existing skills that benefit most from this triad

| Existing skill | Where the triad plugs in |
|---|---|
| `/architect` | Run `/first-principles` before sketching when a design hits an apparent framework/vendor ceiling; score candidate boundaries with `/api-design`'s 6 lenses; walk Andres through open architectural forks with `/decisions`. |
| `/grill-with-docs` | Use `/api-design`'s "Designing with the user" (What / Who / When-Where / How) to separate business rules from mechanisms before cutting tickets; hand off to `/decisions` for async/mobile/voice follow-up calls. |
| `/diagnosing-bugs` & `/debug` | When a bug looks like "third-party library limitation" or two fixes already failed, escalate to `/first-principles` to locate the exact enforcing layer before bolting on a workaround. |
| `/interrogate` | Feed `/api-design`'s 6 lenses as adversarial attack axes (duplicate state, leaky seams, complected flags, non-idempotent mutations). |
| `/thoven-designer` | Already pushes "rethink from first principles" (`LEARNINGS.md`); `/first-principles` gives the structured mechanism when a UI/component limit looks fixed, and `/decisions` presents one visual choice cleanly. |
| `/simplify` | Pairs directly with `/api-design` (spotting fake seams, duplicate state, and complected axes to delete) and `/swarm` (6 disjoint lenses + lossless skeptic pass). |
| `/catch-up` & `/workspace` | `/catch-up` orients in 3 seconds, `/decisions` settles open calls one at a time, `/workspace` writes confirmed rulings to Spec/Architecture/Log. |

## 4. 10× leverage for a nontechnical founder

- **Kills the "I'm confused" wall (69 turns / 27 sessions):** `/catch-up` bans internal engineering exhaust (hashes, ticket codes, branch names, heartbeats, worker-by-worker dumps) and forces 60–120 word theme-grouped orientation, then hands off to `/decisions` for one call at a time with a clear hinge (*"Only pick B if you need X"*).
- **Works where Andres actually decides (voice, phone, Linear):** Plain Markdown, spacious 3-line openers, no `AskUserQuestion` widgets that trap multi-question numbering (`q1 ... q2 ... from round 5`).
- **Breaks false technical ceilings:** Nontechnical founders get blocked hardest when an agent confidently says *"the API/library doesn't support that, so let's add a workaround."* `/first-principles` forces primary-source proof down to `file:line` and puts a small purpose-built layer on the table.
- **Turns "simplify this" into a real deletion engine:** Instead of cosmetic cleanup (`/deslop`) or read-only critique (`/thermos`), `/simplify` actively hunts the 40–50% deletion path while protecting user-facing features.
- **Cheaper, sharper parallel intelligence:** Upgraded `/swarm` stops burning 1,002 Opus subagents on raw exploration while preventing fast-model hallucinations from reaching Andres via the mandatory lossless strong synthesis pass.
- **10-second PR confidence:** `/pr-brief` exposes stray commits immediately and shows app-code vs. test ratio visually so Andres knows whether a 500-line PR is 450 lines of tests and 50 lines of product code.

## 5. Principles to harvest into existing skills (even from rejected skills)

1. **From `effect` — Boundary Rules (Truthful reads, Idempotent/accounted retries, Visible exhaustion):**
   - Never convert a read failure/outage into `undefined` or an empty list; return an explicit failure state (reinforces Thoven's `LoadFailed` rule across backend services and frontend data hooks).
   - Retry only proven-idempotent operations, accounting every retry through the same rate-limit/concurrency gates, and leave exhausted failures visible.
   - *Where to harvest:* `enforcement/rules/architecture-judgment.md` or `/api-design` + `/review-change` Standards when next refined.
2. **From `effect` — Source Rule & Oxlint Rule Bar:**
   - Installed package source (`node_modules/<pkg>`, bundled `AGENTS.md`) beats training memory; custom Oxlint rules require a crisp correctness/boundary signal (never fragile style/naming heuristics); caches need explicit capacity + zero TTL on failures.
   - *Where to harvest:* `skills/dev/check-build` / `frontend` Oxlint authoring guidance.
3. **From `pr-brief` — Stray-commit pre-check & App-vs-Tests size bar:**
   - Checking `git log --oneline $B..HEAD` for stray commits before briefing/opening a PR and showing real-code vs. test share prevents hidden regressions riding along on shared branches.
   - *Where to harvest:* `enforcement/rules/branches-and-prs.md` ("PR body") if Andres wants PR bodies to carry the size bar alongside `mattpocock-skills:pr`.
4. **From `api-design` — Disproof-first auditing & cross-lens convergence:**
   - Requiring every audit worker to try to disprove its own finding first (cap ~6 findings) and ranking by convergence across independent lenses directly improves `/review-change` and `/thermos` signal-to-noise.
5. **From `swarm` — Never pre-filter before synthesis & never echo unverified fast-worker claims:**
   - Now embedded directly in `enforcement/skill-overrides/swarm.SKILL.md` and worth carrying into `/research` and `/dispatch-work` fan-outs.

## 6. Upstream reference manifest

Captured 2026-12-10 from `https://skills.kitlangton.com/.well-known/skills.json` so future upstream updates can be diffed by SHA-256:

| Slug | Upstream URL | Upstream SHA-256 | Thoven status |
|---|---|---|---|
| `swarm` | `https://skills.kitlangton.com/skills/swarm/SKILL.md` | `3ea508e555674a988757d1b740bb6169f5a541770c1cf861200fe1661cefbd8b` | Adopted → `enforcement/skill-overrides/swarm.SKILL.md` |
| `api-design` | `https://skills.kitlangton.com/skills/api-design/SKILL.md` | `f49476638fb28083d0293f3629ad5fab0f9dfeb6c437a9dcca705f17914d95f2` | Adopted → `skills/dev/api-design/SKILL.md` |
| `simplify` | `https://skills.kitlangton.com/skills/simplify/SKILL.md` | `61c4d63e56a2b0c8436596e5e19e8d3df29209325e77cde5166c9e038ac7e6da` | Adopted → `skills/dev/simplify/SKILL.md` |
| `first-principles` | `https://skills.kitlangton.com/skills/first-principles/SKILL.md` | `70e93d1b0ed75ee3d1b00701b311cb272b551ce2b069582540f5407ad55d1d2e` | Adopted → `skills/dev/first-principles/SKILL.md` |
| `decisions` | `https://skills.kitlangton.com/skills/decisions/SKILL.md` | `9779ad8a145275c96c6e826969bddae3c02979d7e4b17160571884174d6cdce4` | Adopted → `skills/dev/decisions/SKILL.md` |
| `catch-up` | `https://skills.kitlangton.com/skills/catch-up/SKILL.md` | `00c31990e6a7cb0c394dee8318a58fee6b51291517415cde4275cb21c8c79dc9` | Adopted → `skills/dev/catch-up/SKILL.md` |
| `pr-brief` | `https://skills.kitlangton.com/skills/pr-brief/SKILL.md` | `866eb70743a1b072ee07a809f07c847aaf4c25ede77f7f5d98ab59fd3739fdc8` | Adopted → `skills/dev/pr-brief/SKILL.md` |
| `effect` | `https://skills.kitlangton.com/skills/effect/SKILL.md` | `555dc33c927ebb461cc59014ab7e520c1df955e779db4a84a10cc810f0ee200b` | Rejected (principles harvested above) |

To check for upstream changes later:

```bash
curl -sL https://skills.kitlangton.com/.well-known/skills.json | jq -r '.skills[] | "\(.slug)\t\(.sha256)"'
```
