# Design a workflow

Read this when no row in the [skill index](skill-index.md) and no block in [workflow-blocks.md](workflow-blocks.md) fits, or the work is a large migration, an ambitious multi-part change, or work Andres reviews after stepping away. The deliverable before any code is the workflow: phases that scale rigor to the task, run each unit as an experiment, and leave a trail Andres can audit when he comes back.

Read the Principles section of poteto-mode first. Each principle named below is its `principle-<name>` leaf skill.

## 1. Frame

Write down, before the run starts:

- Done, as a falsifiable predicate (principle-prove-it-works).
- Scope in rough units and effort, with the blockers grounding surfaced.
- The rigor level, biased high. A one-way door or a high blast radius gets more gates and artifacts; a reversible, low-stakes step gets fewer. Rigor is gates and artifacts, not "try harder".

Show Andres the framing and its tradeoffs. Reversible work proceeds (principle-never-block-on-the-human); a run of hours earns one checkpoint. Done when the predicate, the scope and the rigor level are written down.

## 2. Design the phases

- Cut the work into atomic units that each land on their own. Riskiest unknown first; scaffold and verification before features (principle-foundational-thinking).
- Build the check before the work, with a baseline taken from the pre-change state, so each check reads old value against new.
- An unproven tool, API, vendor or platform limit goes to `/first-principles` before designing a workaround: trace where the limit lives, spike the riskiest assumption, and gate on a measurement.
- A one-way-door design decision goes to `/architect`, which runs `/arena`. Mechanical work whose shape is already concrete skips it, and a settled design gets no second arena (principle-laziness-protocol).
- Fan out only across seams, each writing worker on its own worktree or branch (principle-separate-before-serializing-shared-state): use `/swarm` (optional pre-scout, parallel cheap breadth, one lossless strong synthesis pass, optional spikes) for audits, exploration or multi-track checks, and `/dispatch-work` for ticketed builds.
- Name, per unit, the routed skills it loads from the index.

Done when the phase list is written down. That list is what Andres reviews.

## 3. Run each unit as an experiment

State the hypothesis, make the smallest change, measure it against the predicate on the real artifact, keep it if it advanced, and revert it if it did not. Verify each unit before the next starts (principle-sequence-verifiable-units).

- Inspect the artifact, never a self-report. A pass that comes too easily points at the observation method first.
- Pair delegated work with a judge. A worker that games the gate gets reset under a harder contract; a wrong gate gets fixed in its own change.
- Each verdict is VERIFIED, NOT VERIFIED or INCONCLUSIVE. INCONCLUSIVE is not a pass, and a negative stays in the trail.

## 4. Keep the trail

The trail is the build's board thread ([standing rules](../../dispatch-work/references/standing.md), "The thread"): one reply as each unit lands, with its hypothesis, check and verdict. The thread and the diff together let Andres come back and trust the work.

## 5. Verify and hand back

Check the whole against the step 1 predicate on the real product, beyond the harness. Encode any correction that recurred as a gate, a lint, a check or a script (principle-encode-lessons-in-structure).

Hand back with `/catch-up` for the plain-English overview (rigor level, what is verified against the predicate and the thread link), `/pr-brief` before any PR merge or review ask, and `/decisions` to walk open calls one per message.
