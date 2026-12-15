# Design-system lookup and implementation compliance

Use for a specific system lookup, component audit, or implementation check. Visual design and critique begin in [SKILL.md](../SKILL.md). Popups and footers are [dialogs](dialogs.md); rhythm, icon alignment and phone layout are [layout](layout.md); the build check is [check](check.md).

## Pitfalls

- Use the assigned colour step as is, without converting, re-measuring or comparing it to stock Tailwind; a suspected palette inconsistency goes to its own ticket. (LEARNINGS 2026-08-17)
- In implementation take layout, copy, flow and every value from the Paper frame (`get_jsx`, `get_computed_styles`) at each width, desktop and phone, by SKILL.md "Authority". Take each loading, empty, error and pressed state the frame does not draw from `docs/design/async-states.md` and the shipped primitives (a save or send action copies the Send notes button, see Standing checks), never from a proto, whose states are a sketch. With no Paper frame, take values from tokens and ask Andres before adding a ramp role or hue to fit one. (LEARNINGS 2026-10-09, 2026-10-22; root LEARNINGS 2026-11-08)
- A Paper frame against a token module or shipped component is settled by the law's "Authority". When a decision and a proto or shipped component disagree with no frame to settle it, name the tier first: an enforced standard (the typefaces, anything with a token module and test) is a code defect, an emergent primitive means amend the decision, and Andres rules either way. (LEARNINGS 2026-08-28)
- Give the ledge only to list rows that need action; every other row is flat, and each row shows the verb or its status mark, not both. A row's open action is a neutral 3D button, and the row highlight alone marks what is currently showing. (LEARNINGS 2026-08-11, 2026-10-22)
- Render every stateful icon as a duo glyph through `components/ui/icon.tsx` with a hue, sitting straight on its row or panel with no tile behind it, and count two paths in the rendered SVG before calling the UI done. (LEARNINGS 2026-09-30, 2026-10-22)
- Check every motion finding against `design/buttons.md` and `lib/press-tokens.ts` before relaying it, say who decided what, and give each verifier brief's MOTION section the same read. (LEARNINGS 2026-10-09)
- When adding to a version Andres liked, give the new element one of that version's existing text styles and its spacing, at a peer's weight rather than a hero's. (LEARNINGS 2026-10-10)
- Show an option the user cannot take as unselectable, like other unavailable options; a race the UI cannot prevent reads as an ordinary "just taken" and the options reload. (LEARNINGS 2026-10-14)

## Classify, then open one file

Before reading the design system, run:

```bash
classify ~/.agents/skills/thoven-designer/evals/classifier.json
```

stdin is the question. Done when a JSON record is in context.

Resolve the task path before using the source suggestion. If `status` is `answered`
and `fork` is binding:

- `fork` = `design_here` and binding → return to [Design and critique](../SKILL.md#design-and-critique).
- `fork` = `route_to_skill` and binding → read [Route out](sources.md#route-out) and invoke that skill.
- `fork` = `needs_andres` and binding → stop and ask. Do not invent a lock.
- `fork` = `answer_here` and binding → use `source`: open its mapped owner when binding,
  otherwise read [sources.md](sources.md) to locate the owner. For a lookup, read the owning
  code and tests before derived prose.

The classifier's `source` answer applies only to the lookup path. Design and critique choose
their references through the main workflow, including the Paper frame comparison when an approved design applies.

If `status` is `undecided` or `fork` is non-binding, resolve the task from the request and
the main workflow; use [sources.md](sources.md) for lookup owners and specialist routing.

| `source` | Open |
|---|---|
| `colour_palette` | `tools/build-palette.mjs` and `__tests__/palette.test.ts` |
| `type_ramp` | `app/globals.css` type roles; `__tests__/type-roles.test.ts` and `lib/cn-type-roles.test.ts`; role selection in `design/typography.md` |
| `buttons` | `lib/live-lesson-tokens.ts` (`thovenButtonTokens`) and `components/ui/thoven-button.tsx` |
| `icons` | `lib/icon-tokens.ts` |
| `motion` | `lib/motion-config.ts` |
| `layout` | `design/layout.md`; rhythm, type and alignment rules: [layout](layout.md) |
| `lexicon` | frontend `design/lexicon/LEXICON.md` |
| `components_ui` | `design/components.md`, and `design/blocks.md` for a composite, then [Does it already exist](sources.md#does-it-already-exist) |
| `stack_md` | frontend `DESIGN.md#build-or-take` |
| `design_md` | `DESIGN.md` |

A token question the table does not name: `design/tokens.md` lists every token module and what it
locks.

## Text and neutral colour decisions

For a content title or supporting text, read `design/typography.md` and its named CSS/test owners.
A title's semantic heading level does not choose its display face. Use the existing content-title
role and its family; do not introduce a new type framework or a one-off size. Pair supporting
labels and values with `text-supporting` and an existing size role. Check the compiled result
through `cn()` before changing a shared role. Essential names, dates, and instructions use readable
supporting text; muted and disabled treatments require a state-specific reason.

For neutral colours, follow `tools/build-palette.mjs`, `app/globals.css`, and `design/color.md`.
Check contrast independently of hue. Neutral ledges and focus paint must follow their shared tokens.
The named stage solid requires an approved consumer; adding it does not authorize replacing overlays.
Keep page backgrounds separate from header styling. A bounded adoption lists its consumers and checks
other affected pages without turning into a platform-wide migration.

## Auditing a component

Given a file:

1. Read the file first.
2. For each concern actually present, open the binding source from the classify table above. Not the derived doc.
3. Classify every finding. Hard violation (enforced lock). Drift (declared lock). Unruled (needs a decision, not a score).
4. Run [Silent failures](#silent-failures).
5. Give `file:line` and the source that makes it a finding.

## Silent failures

Each of these passed a class-list check and showed wrong on screen.

**A hue that is not a generated ramp paints stock Tailwind.** Check it is in `PALETTE` in
`tools/build-palette.mjs` before using it.

```bash
grep -c "^\s*--color-<hue>-" app/globals.css
```

Zero means it is not ours.

**Conclude "no CSS" only after a cold start with `.next` removed.** A long-running dev server
serves a stale sheet. Next's webpack cache keys the Tailwind compile on the content of
`app/globals.css`, so classes in a newly created file stay missing through a restart and a `touch`.
Compare the stylesheet's byte length across edits.
`document.styleSheets` gives false negatives. Fetch the href and search the escaped text.

A deleted colour token makes `bg-x` a silent no-op. Pair any deletion with a repo-wide scan that
has a floor on the file count.

Comma-separated arbitrary values emit CSS. Tailwind rewrites every colour slot in a multi-layer
`shadow-[…]` to `var(--tw-shadow-color, …)`, so one `shadow-<colour>` utility repaints every layer.

## Reviewing in a browser

The browser is Andres's, not a scratch surface.

- Review at his viewport. Ask the size.
- If you resize, zoom, or navigate, restore it before handing control back.
- Name the route and the viewport when you hand over a URL.
- Check the surface while the window changes size.

## Standing checks

- `components/ui/` holds primitives only (`__tests__/invariants/ui-boundary-scan.test.ts`).
- A design that changes a component a page uses follows `DESIGN.md` “Changing a shared component” before anything is built.
- Raw `<button>` only inside `components/ui/`. Chevrons, spinners and close buttons come from the component that owns them.
- No raw colours. `bg-blue-600`, hand-rolled shadows and hex literals route through tokens. Write the palette name (`bg-amber-600`, `text-gray-500`, `border-gray-200`); the stock shadcn names (`bg-primary`, `text-muted-foreground`, `border-border`) are frozen.
- `__tests__/library-use-scan.test.ts` enforces the three lines above per file: a file adds none, and a count only goes down.
- A new block gets a row in `design/blocks.registry.json` naming its purpose and who draws loading, empty and error, before `pnpm run design:catalogue` regenerates the index (frontend `CLAUDE.md`).
- Focus rings are `:focus-visible` only.
- The 44px tap minimum comes from the transparent hit-area pseudo-element in `design/buttons.md` (Hit target row). Never enlarge a component's visible size to meet it.
- Every component covers loading, empty, error and disabled before it is called done.
- An action that saves or sends runs ThovenButton's full state machine: `loading` with `loadingLabel`, `success` with `successLabel`, and its error as a `role="alert"` footer line. Copy `components/teacher/private-lessons/session/SendNotesButton.tsx` with `components/teacher/private-lessons/session/useSendNotes.ts`, `components/teacher/private-lessons/session/sendErrorCopy.ts` and the send footer in `components/teacher/private-lessons/session/SessionBody.tsx`. A hand-drawn spinner, chip or error style is a defect.
- Values found by feel go through `dialkit` and land as a token module at **Build**, not during Design. While a surface is still being designed the value lives in the proto.
