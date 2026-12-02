# Architecture judgment

How to shape code so the design outlives the change. The law's "Truth order" puts the Spec, `DESIGN.md` and the money, privacy and sign-in invariants above old tests, lint rules and quirks; this page is how to build to it. A bullet that an installed skill owns names that skill: load it for the method.

## Modules and ownership

- **Deep modules.** A small interface hides the branching (`codebase-design`).
- **One owner per rule.** A rule lives in one module and callers ask it (`principle-model-the-domain`).
- **Lifecycles apart.** Things that change on different clocks, such as money and display copy, or server state and form state, live in separate modules.
- **Legacy at the edge.** A shape that must survive, such as a wire format or a stored value, lives in one adapter with its delete condition written beside it. The inside speaks the new shape.

## Interfaces and contracts

- **Illegal states unrepresentable.** Closed result types and enumerated variants replace overlapping booleans (`principle-type-system-discipline`).
- **Safe defaults.** A new option is opt-in, and the call with no options does the safe thing.
- **Narrow seams.** An adapter carries each difference, and callers never branch on which adapter they hold (`principle-boundary-discipline`).

## Extending and refactoring

- **Search, then extend.** `graphify` and `rg` find the module that owns the job; extend it before adding a sibling.
- **Rule of Three, by kind.** A decision (a business rule) gets one owner at once. A shape (markup, types) stays local until its third use.
- **Friction is a stop sign.** When the seam does not fit, propose deepening it: ask main in one line with the caller count and the blast radius. A flag, shim or string match is not the answer (`principle-redesign-from-first-principles`).
- **Contracts only.** Tests lock the Spec's rules and the invariants at their seam. A test that pinned old structure is rewritten at its owner and named in the report's Rulings with the line that supersedes it.
- **Silence.** When a test names a user-visible behaviour and the Spec says nothing about it, ask main in one line before deleting it.
