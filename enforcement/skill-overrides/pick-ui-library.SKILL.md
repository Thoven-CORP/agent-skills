---
name: pick-ui-library
description: Pick the library for a frontend task from Thoven's stack, then a curated list — primitives, toasts, drawers, loading placeholders, text that changes, command menus, OTP, numbers, charts, virtualization, drag and drop, state, styling.
---

# Picking the right library

Match a frontend task to the one library that owns its job, and recommend it. Thoven's stack comes
first; the curated list below covers the jobs it does not name.

## Steps

1. **Name the job**, not the library the user named. "Show a dropdown" is an unstyled-primitive job.
2. **Read the frontend's stack.** `~/thoven/frontend/DESIGN.md`, sections "Stack" and "Primitives",
   names the library for each job it owns and what never to use for it. When the job is there, that
   row is the answer. Done when you have read both sections.
3. **Check `package.json`.** A listed library already installed is used as it is. "Not installed
   yet" is no reason to refuse one (DESIGN.md, "Primitives").
4. **Recommend one library**, say what it does for this job in one sentence, and wire it up if the
   request asks for that. A job neither the stack nor the list covers: say so, then recommend from your
   own knowledge as outside the list.

## Thoven's stack in brief

DESIGN.md is the source; these rows are what it says on 2026-12-02, so re-read it when they disagree.

- **Unstyled interactive parts** (dialog, menu, popover, select, sheet, slider, tabs, tooltip):
  Base UI (`@base-ui/react`), wrapped as a Thoven component. The frontend is moving off Radix: a
  Radix part moves to Base UI in the change that next fixes it, and `design/components.md` marks
  those parts `on Radix`. React Aria stays on the date widgets already using it.
- **Drawers and bottom sheets**: Base UI `Drawer`, through `ThovenSheet`
  (`components/ui/thoven-sheet.tsx`).
- **Toasts**: Sonner, through `lib/toast`.
- **Loading placeholders**: skullet (`Skeleton` from `skullet/react`).
- **Text that changes while on screen**: torph, through `MorphText` (`components/ui/morph-text.tsx`).
- **Springs, enter and exit, layout animation**: motion, with the presets in `lib/motion-config.ts`.
  CSS does a plain hover or fade. GSAP is for scroll-triggered, scrubbed or pinned sequences only.

## The curated list

For a job the stack does not name. These are deliberate, taste-driven picks from Emil Kowalski's
list; recommend from it before anything outside it.

### UI components & primitives

| Task | Library |
| --- | --- |
| Command menus (⌘K palettes) | [cmdk](https://cmdk.paco.me) |
| One-time password / verification code inputs | [input-otp](https://input-otp.rodz.dev) |
| Customizable GUIs / control panels | [Leva](https://github.com/pmndrs/leva) |

### Motion & visuals

| Task | Library |
| --- | --- |
| Numbers whose digits roll (prices, stats) | [NumberFlow](https://number-flow.barvian.me); a count that changes in place is `MorphText` |
| 3D globes | [Cobe](https://cobe.vercel.app) |
| Dynamic OG images (HTML/CSS → SVG) | [Satori](https://github.com/vercel/satori) |
| Syntax highlighting | [shiki](https://shiki.style) |

### Charts

| Task | Library |
| --- | --- |
| Real-time / streaming charts | [Liveline](https://github.com/benjitaylor/liveline) |
| General charts (static or interactive dashboards) | [recharts](https://recharts.org) |

The split: if data points arrive live and the chart scrolls with time, use Liveline. Everything else is recharts.

### Interaction & performance

| Task | Library |
| --- | --- |
| Drag and drop | [dnd kit](https://dndkit.com) |
| Virtualization (long lists, large tables) | [Virtuoso](https://virtuoso.dev) |

### State & styling

| Task | Library |
| --- | --- |
| State management | React Context, as the frontend's `CLAUDE.md` sets; [zustand](https://zustand.docs.pmnd.rs) only when Andres rules on it |
| Constructing `className` strings conditionally | [clsx](https://github.com/lukeed/clsx) |
| Type-safe, variant-driven styling for Tailwind | [cva](https://cva.style) |
| Theme switching / dark mode (no flash on load) | [next-themes](https://github.com/pacocoursey/next-themes) |

The styling split: clsx for ad-hoc conditional classes; cva when a component has real variants (size, intent, state) that deserve a typed API. They compose — cva uses clsx-style inputs internally.

## Common mismatches to catch

- **Toasts built by hand or with a modal library** → Sonner, through `lib/toast`.
- **A `<div>`-based dropdown/dialog with manual focus handling** → Base UI, which handles accessibility, focus trapping, and dismissal. A new Radix import → its Base UI part.
- **Text or a count swapped by re-rendering** → `MorphText` (torph); digits that roll → NumberFlow.
- **Grey bars or a pulsing block drawn by hand** → skullet.
- **Rendering a 1,000+ row list directly** → Virtuoso before reaching for pagination hacks.
- **A `useState`-per-component web of props for shared state** → a React Context.
- **Template-literal className ternaries three conditions deep** → clsx (or cva if it's variant-shaped).
