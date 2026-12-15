# Architecture judgment

Read this before you add a module, flag or shim, or change a seam, in an ad-hoc fix, an upgrade or a ticket build. The law's "Change code at its owner" and "Authority" hold; this page is how to build to them.

Within the files the outcome needs, reuse what is sound, restructure what is bent and retire what is stale; the module's seam says which tool fits. Anything else you see is a Noticed line (law, "Stay on the outcome").

## Contracts and quirks

A contract is an intentional product rule: shipped user-visible behaviour on `main`, a Rule or Invariant in an Active doc, `DESIGN.md`, and the money, privacy and sign-in invariants. A quirk is incidental: an old framework default, a legacy shim, an accidental side effect, a test that pins how a thing works instead of what a caller sees. Hold every contract exactly. Over a quirk, adopt the cleaner modern default and measure the effect. A test that names a user-visible behaviour no Active doc names is a question to main in one line before you delete it.

## Modules and ownership

- **Deep modules.** A small interface hides the branching (`codebase-design`).
- **One owner per rule.** A rule lives in one module and callers ask it (`principle-model-the-domain`).
- **Lifecycles apart.** Things that change on different clocks, such as money and display copy, or server state and form state, live in separate modules.
- **Legacy at the edge.** A shape that must survive, such as a wire format or a stored value, lives in one adapter with its delete condition written beside it. The inside speaks the new shape.
- **Deletion test.** Picture deleting a wrapper: if its complexity returns in every caller it earns its place, otherwise inline it.

## Interfaces and contracts

- **Illegal states unrepresentable.** Closed result types and enumerated variants replace overlapping booleans (`principle-type-system-discipline`).
- **Safe defaults.** A new option is opt-in, and the call with no options does the safe thing.
- **Narrow seams.** An adapter carries each difference, and callers never branch on which adapter they hold (`principle-boundary-discipline`).
- **Truthful reads.** A read failure or outage returns an explicit failure state, never `undefined` or an empty result.
- **Idempotent, accounted retries.** Retry only proven-idempotent calls through the same rate-limit and concurrency gates, and leave exhausted failures visible.
- **Six boundary lenses.** Judge APIs and module seams with `/api-design` (single source of truth, functional core / imperative shell, parse don't validate, declarative replace, orthogonality, encapsulation).

## Extending and refactoring

- **Search, then extend.** `graphify` and `rg` find the module that owns the job; extend it before adding a sibling.
- **Rule of Three, by kind.** A decision (a business rule) gets one owner at once. A shape (markup, types) stays local until its third use. A file two areas read lives where the placement scan says.
- **A bent seam is deepened, not routed around.** A seam is bent when callers must know its internals (fake fields, string-matched errors), a new case needs an opt-out flag, a shim or a copied host, or its tests pin how it works instead of what a caller sees. Deepen it at its owner (`principle-redesign-from-first-principles`), and test a "can't" at its real layer with `/first-principles` before a workaround lands.
