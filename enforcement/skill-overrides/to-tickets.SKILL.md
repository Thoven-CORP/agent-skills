---
name: to-tickets
description: Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).
---

# To Tickets

Break a plan, spec, or conversation into a set of **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

## Process

### 1. Gather context

Work from whatever is already in the conversation context. If the user passes a reference (a spec path, an issue number or URL) as an argument, fetch it and read its full body and comments.

### 2. Explore the codebase (optional)

Read the code if you have not yet. Ticket titles and descriptions should use the project's domain glossary vocabulary, and respect ADRs in the area you're touching.

Look for a prefactor that makes the implementation easier.

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets.

<vertical-slice-rules>

- Each slice cuts a narrow but complete path through every layer (schema, API, UI, tests): vertical, never a horizontal slice of one layer
- A completed slice is demoable or verifiable on its own
- Each slice is sized to fit in a single fresh context window
- Any prefactoring should be done first

</vertical-slice-rules>

Give each ticket its **blocking edges**: the other tickets that must complete before it can start. A ticket with no blockers can start immediately.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand–contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch. When even the batches can't stay green alone, keep the sequence but let them share an integration branch that all block a final integrate-and-verify ticket; green is promised only there.

### 4. Quiz the user

Present the proposed breakdown as a numbered list. For each ticket, show:

- **Title**: short descriptive name
- **Blocked by**: which other tickets (if any) must complete first
- **What it delivers**: the end-to-end behaviour this ticket makes work
- **Workflow**: in a Thoven Project, the ticket's Workflow (see the Thoven paragraph in step 5), so Andres confirms it with the slices

Ask the user:

- Does the granularity feel right? (too coarse / too fine)
- Are the blocking edges correct: does each ticket only depend on tickets that genuinely gate it?
- Should any tickets be merged or split further?

Iterate until the user approves the breakdown.

### 5. Publish the tickets to the configured tracker

Publish the approved tickets. **How** depends on the tracker `/setup-matt-pocock-skills` configured; the tickets are the same either way, only the shape of the blocking edges changes:

- **Local files** → write one file per ticket under `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01` in dependency order (blockers first). Each file's "Blocked by" lists the numbers/titles it depends on. Use the per-ticket file template below: one ticket per file, never a single combined file.
- **A real issue tracker (GitHub, Linear, …)** → publish one issue per ticket in dependency order (blockers first) so each ticket's blocking edges can reference real identifiers. Use the platform's native blocking relationship where it has one; otherwise set each ticket's "Blocked by" to the blocking issues. If the source was an existing issue, make each ticket its sub-issue (tracker doc's operation). Apply no triage label: the workspace allows only `Follow-up` and `Tech debt`, and a Thoven ticket is ready for an agent when it carries Exit criteria and a Workflow.

Work the **frontier**: any ticket whose blockers are all done.
Leave any parent issue open and unchanged.

<local-ticket-template>

# <NN>: <Ticket title>

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer implementation list.

**Blocked by:** the numbers/titles of the tickets that gate this one, or "None (can start immediately)".

**Exit criteria:**

- [Outcome a person can see or a caller can observe.] Measured: [the one check that cannot pass while the outcome is false].

</local-ticket-template>

In a Thoven Project, cut tickets from the Slices: one ticket per Slice, or per few Slices that share a proof. A Slice other Slices build on is cut first, and its ticket blocks theirs. Big work becomes sub-issues of one parent: the build slices, the slices that run in parallel, and one QA issue (orchestrate's `references/design-a-workflow.md`, "Split into slices"). A Project doc write follows workspace's `references/writing-standard.md`. Use the Build issue template in Linear and fill its sections. What to build links the Slice. Build from links the Rules, screens and existing modules. Outcome links the Spec rule the ticket serves.

**Exit criteria** are examples of the outcome, never its boundary (law, "Done is the outcome"): three to ten exit lines, at least one per role and journey the ticket reaches, each one outcome a person can see or a caller can observe, then "Measured:" and the one check that cannot pass while the outcome is false. ("A failed save keeps the text and says Try again. Measured: a test that fails the save request and reads the field and the message.") An exit line names any runtime check the work adds, and asks for a test of it only where the law's "Tests come from decisions" does.

**Workflow** sits under Exit criteria, written at cut. Run `orchestrate` on each ticket: it classifies the ticket and writes the Class line, Blocks, Principles, Steps, Moments and Main steps from its workflow blocks. Then run `prompt-generator`: it writes each step's why and done lines and one Check per exit line, made from that line's Measured. After publishing, read each ticket back from Linear and run the Workflow gates on it (`prompt-generator`, step 6).

<issue-template>

## Parent (optional)

The parent issue's title followed by its reference on the tracker.

## What to build

The end-to-end behaviour this ticket makes work, from the user's perspective, not layer-by-layer implementation.

## Exit criteria

- [Outcome a person can see or a caller can observe.] Measured: [the one check that cannot pass while the outcome is false].

## Blocked by

- A reference to each blocking ticket, or "None (can start immediately)". Omit this section when blockers were set as native edges.

</issue-template>

Leave code snippets out: they go stale fast. Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it and note briefly that it came from a prototype. Trim it to the decision.
