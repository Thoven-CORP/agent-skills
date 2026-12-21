### Refactoring

**You own the contracts. The structure changes. The contracts hold.** Distinct from Feature, which adds behavior, and Bug fix, which corrects it.

If the cleanup reveals a missing feature or a real bug, split it out and ship the structural change first against the pinned contract. A redesign is allowed, but name it and route to Feature. Large or cross-cutting structural work belongs to the **orchestrate** skill's design-a-workflow. This playbook is the focused-to-medium change.

1. Pin the contracts first: the Spec's rules, the money, privacy and sign-in invariants, and the flows Andres named. Trace the affected subsystem to find which apply, and have a test or check hold each at its seam. Current structure and incidental behavior are free to change; a behavior the Spec does not name goes to main in one line. Type check and lint are not a pin.
2. Name the structure the code is missing per **principle-model-the-domain**. Boring code stays when the shape is already clear and local. The reshape must delete branches or invalid states, not add indirection.
3. Name the target shape. State what the module layout, types, and call graph should be if built today (**principle-foundational-thinking**, **principle-redesign-from-first-principles**). If the target crosses a function boundary, run the **architect** skill for the shape before the move.
4. Subtract before you add. Delete dead code, collapse one-caller wrappers, drop redundant validators, and remove orphan references before introducing the new shape (**principle-subtract-before-you-add**). The smallest change that reaches the target shape ships (**principle-laziness-protocol**). A speculative cleanup that "might help" gets reverted.
5. Move in small steps, each keeping the contract tests green. For API reshapes, migrate every caller and delete the old API in the same wave (**principle-migrate-callers-then-delete-legacy-apis**). No compatibility shims, no parallel old-and-new paths. Spot-check every rename against the actual files. Renames silently miss usages in strings, prose, and back-references. Delegate the mechanical edits to a subagent when it pays, with a specific scope (file paths, the names being moved, the contracts to hold).
6. Prove each contract holds on the real artifact, not "it compiles" (**principle-prove-it-works**). For larger reshapes, run a contract check: a script that diffs old-vs-new outputs for the fields the contracts name, or a smoke run on the matching surface via the relevant control skill.
7. Confirm the change is worth keeping. The success measure is reduced reader load (**principle-minimize-reader-load**). If the diff does not lower reader load somewhere, revert it.
8. Rebase into small ordered commits. A subtraction commit, then the reshape, then any follow-on cleanup. Shape them with the **sequence-verifiable-units** principle skill, so each slice keeps the contracts green before the next. Run **Opening a PR**.

**Reply:** the structure that changed, the contracts you held it to, the proof each holds, each test or rule you rewrote and the line that supersedes it, the reader-load delta, what shipped and what got reverted. No new behavior.
