# Architecture judgment

Read this before you add a module, flag or shim, or change a seam. It serves every session: ad-hoc fixes, upgrades and ticket builds. The law's "Truth order" ranks contracts over quirks; this page is how to build to it.

The goal is a healthier codebase, not a side. Reuse what is sound, restructure what is bent, retire what is stale, and leave each file more accurate than you found it. The module's seam says which tool fits.

## Contracts and quirks

A contract is an intentional product rule: the approved Spec, `DESIGN.md`, the money, privacy and sign-in invariants, the flows Andres named. A quirk is incidental: an old framework default, a legacy shim, an accidental side effect, a test that pins how a thing works instead of what a caller sees. Hold every contract exactly. Over a quirk, adopt the cleaner modern default and measure the effect.

- **Protected tests.** A test on `config/merge-check-protected.txt` is a contract; changing it takes Andres's yes.
- **Silence.** A test names a user-visible behaviour and the Spec says nothing about it: ask main in one line before deleting it.
- **Rewrite at the owner.** A test or lint rule that pins a quirk is rewritten where it lives (the test file, the lint plugin, `.oxlintrc.json`) and named in Rulings with its superseding line. The design stands and CI follows it.
- **A lint failure points at a primitive.** Fix the primitive. A suppression or workaround that satisfies the rule and leaves the primitive bent is the failure.

## A bad seam

Callers must know its internals (fake fields, string-matched errors), a new case needs an opt-out flag, a shim or a copied host, or its tests pin how it works instead of what a caller sees.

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
- **Truthful reads.** Never turn a read failure or outage into `undefined` or an empty result; return an explicit failure state.
- **Idempotent, accounted retries.** Retry only proven-idempotent calls through the same rate-limit and concurrency gates, and leave exhausted failures visible.
- **Six boundary lenses.** Judge APIs and module seams with `/api-design` (single source of truth, functional core / imperative shell, parse don't validate, declarative replace, orthogonality, encapsulation).

## Extending and refactoring

- **Search, then extend.** `graphify` and `rg` find the module that owns the job; extend it before adding a sibling.
- **Rule of Three, by kind.** A decision (a business rule) gets one owner at once. A shape (markup, types) stays local until its third use. A file two areas read lives where the placement scan says.
- **Friction is a stop sign.** When the seam does not fit, propose deepening it: ask main in one line with the caller count and the blast radius. A flag, shim or string match is not the answer (`principle-redesign-from-first-principles`); test a "can't" at its real layer with `/first-principles` before a workaround lands.
