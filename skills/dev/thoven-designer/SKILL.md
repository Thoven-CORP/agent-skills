---
name: thoven-designer
description: Critique or polish a Thoven surface; draw or edit frames in Paper; compare a build with its frame; find an existing component, token or design ruling; or check a surface before it is done. Laying out a new or redesigned screen starts with compose-screen.
---

# Thoven Designer

Judge a surface on the rendered page, never on its class list or its token match. `toHaveClass` passes while the colours fight, and the eye sees edges the box model does not.

## What to reuse

- **The journey stays.** Open the live route and walk the flow the surface sits in. Say what stays and what changes; anything new the ask does not name is a question for Andres.
- **The page is designed** each time, by `compose-screen`, from what its person came to do.
- **Controls come from the finished system.** A button, input, tab set or dialog is the version marked Final, never redrawn and never copied from an old screen (`DESIGN.md` "Still building this system"). When it does not fit its place, change it or make one ([Does it already exist](references/sources.md#does-it-already-exist)).

## Authority

The law's "Authority" ranks code on `main`, frames, labs and docs, and says when a frame is stale. Within that order:

- A frame Andres picked sets the look and interaction it shows. Build its values, and use a token only where it equals the frame's value. A picture nobody picked is direction.
- A token module (`lib/*-tokens.ts`) outranks `DESIGN.md` and `design/*.md`. Where they disagree, the doc is the bug; report it.
- A ruling from Andres binds before any file carries it: apply it, then hand it to `workspace` `capture`.
- Work in the medium Andres or the ticket names. With none named, a screen nobody has built starts in Paper, and a screen that runs in code is redesigned there, on its real route. A lab is a dev route, `app/dev/<topic>-lab/page.dev.tsx`, built from shipped components inside the real page frame; the installed `lab` skill is something else.

## Open the reference before you act

| Task | Open |
| --- | --- |
| A new or redesigned screen, popup, panel, component or flow, or one that reads busy | `compose-screen` |
| A popup, dialog, notice, confirmation, or a footer's buttons | [dialogs](references/dialogs.md) |
| An icon or text beside text; a header, row, list or section card; wrapping | [layout](references/layout.md) |
| Any surface you built or changed, before you say it is done | [check](references/check.md) |
| Drawing, editing or importing a Paper frame | [paper](references/paper.md) |
| A value, a lock, an existing component, an audit of a file | [implementation](references/implementation.md) |
| The work belongs to another skill | [sources](references/sources.md) |

## Critique

1. Look at the rendered surface: each state, at 390 and at the frame's width, with the longest real copy. If you cannot, say what is missing.
2. Say what the person should notice first, understand next and be able to do, and compare that with what the page does.
3. Write each finding as what is visible, what in the composition causes it, how it affects the task, and the change.
4. Make the change and keep what works, then run [check](references/check.md).

New hues, type roles and changes to enforced standards need Andres.

## Report

Lead with the overall judgment and what it means for the person's task, then what stays and the few changes that matter most. A lookup gives the answer, its source and its lock tier. A build beside its frame names the frame and its status, and reports each difference as a question to main.

**Done when** the report says how the page serves its lead job in each state you looked at, gives the result of each [check](references/check.md) step that applies, and names what was not checked.
