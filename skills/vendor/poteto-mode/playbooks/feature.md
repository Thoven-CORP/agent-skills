### Feature

**You own the design. Plan, review, verify.** Delegate implementation. Stay in the lead.

1. Trace the affected subsystem.
2. `architect` for the shape when the ticket spans more than one surface. A single-surface ticket names its shape inline and runs no panel.
3. Decide what runs in parallel: gates before fan-out, disjoint files, services or layers in parallel, and shared writes split per the **separate-before-serializing-shared-state** principle skill, serialized only for a real invariant.
4. Name the data shape and its organizing structure per **principle-model-the-domain** (a state machine over scattered booleans, a table or registry over branching, a typed model over repeated shape assumptions) before logic is written. Delegate code-writing to a subagent when it pays (a fresh context, or parallel slices), with a specific scope: file paths, that shape, and the outcome for each role it reaches. When a multi-surface implementation admits multiple valid shapes (error handling, abstraction layer, test structure), delegate via the **arena** skill instead so the runners surface the alternatives and the cross-judge guards the pick. Surgical edits, re-ground against the source for upstream-derived files. Port shared-primitive improvements to all consumers and verify each. Commit liberally.
5. Prove the outcome on the matching surface for each role and journey it reaches (in Thoven, the **check-build** skill). "Inconclusive" or wrong-surface is not a pass. Flag it.
6. Rebase into small, ordered commits. Stack follow-ups.
   Use the **sequence-verifiable-units** principle skill, building, verifying, and committing each small unit before the next.
7. If the design is contested, `interrogate` before shipping.
8. Run **Opening a PR**.

Code-coupled work (one feature, one migration) goes to a single owner, which fans out after the blocking phase. Parent-level fan-out is for slices that produce independent artifacts (audits, cross-subsystem investigations, competing experiments). Spawn a fresh owner rather than chaining interrupts.

**Reply:** what you built, what you chose and why, the proof per journey, open decisions. Tables for design alternatives.
