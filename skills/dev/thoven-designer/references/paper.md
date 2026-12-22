# Working in Paper

Use when creating or editing a Paper file, or importing a frame into code.

- **A new file starts with its system.** Export the reusable components, tokens and colour system
  into it first, and build its screens from them.
- **Build editable layouts**, nested so each part can be changed on its own, rather than static
  frames.
- **A part that exists in code is copied, never redrawn** (SKILL.md, "What to reuse"). Take it from its live
  page or the frame it already has in Paper, values and all, because a lookalike drifts and "this is why it looks
  poor" (Andres, 2026-11-18, on a marketplace card drawn from memory, said several times).
- **Desktop frames are a 1280×720 window**, the browser window on a 1280×800 laptop, the smallest
  common one; 1440 is a second check. A signed-in frame draws the app at 90%, so a 1280×720 shot
  lays on it one to one; a public page draws at 100% (`DESIGN.md` "Steady and readable"). Andres,
  2026-11-17, THV-1970; a frame drawn at 1440×900 had to be redrawn.
- **A frame is one window.** A page taller than the window is drawn as a top frame and a scrolled
  frame, never one tall frame, so the frames show what the person sees and how the page scrolls
  (Andres, 2026-11-18: "the way it's setup is misleading").
- **Name each frame for what it designs**, the screen and its state, never A, B or C.
- **One source of truth.** Keep the file clean: few lookalike static screens, each tied to the shared
  tokens. Andres, 2026-11-12: "to prevent multiple screens and multiple components changing as we
  design". Paper edits are cheap, so edit a frame in place; copy one only to show a before and
  after in an explanation. Once an option is picked, mark the picked frame "Finalized ·" as you mark
  the losing frames "Superseded ·", and delete the losers when Andres confirms the pick (Andres,
  2026-11-18: "remove any scratch and superseded items"). Before building from or comparing
  against a frame, name it, its status and its last-edit date, and apply the law's "Authority" to
  decide whether it is stale; a frame with no status is a question to Andres, because builds kept
  starting from an old version ("brought back v1 as v3").
- **Exports land in `~/Downloads`.** Paper `export` and `export_combined_pdf` take no output path
  and return the path they wrote. `mv` each returned path into the task's scratch directory, so
  `~/Downloads` holds only Andres's own files.
- **Phone sits beside desktop** in the same step. A state that exists shows its real screen; one that
  does not is a labelled empty box with no invented copy.
- **A different project gets a new file**, and one agent writes in a file at a time. Skip chained
  drop-shadows: they froze Paper.
- **Andres reviews in Paper itself**: no exports for him, no tags or notes inside a mock.
- **Thoven art is the real asset.** Anything that has Thoven art, such as the Passport cover, uses
  its real image, exported from its Paper file or taken from `design/art`, and greyed out when it is
  not made yet. Never draw a stand-in, because it hides how the real art reads at that size
  (inferred reason, approved 2026-11-21; Andres, 2026-11-20: "Use the actual passport artwork").
- **Check the frame before handing it back.** Code linters cannot see Paper, and two `DESIGN.md`
  rules broke in Paper with nothing to catch them (Andres, 2026-11-20: "Piano · Classical, which is
  not how we display it anywhere"; 2026-11-18: "the radius is too wide for an internal block").
  Before a frame goes back to Andres:
  1. Search its text nodes for " · " and expect none outside a list of same-kind items
     (`DESIGN.md`, "never join metadata with a middle dot").
  2. Read each nested container's radius with `get_computed_styles` and confirm it equals the outer
     radius minus the inset between them (`DESIGN.md`, "Nested radii are concentric").
  3. For a dialog frame, pipe its text nodes, one per line, into `python3 ~/.agents/skills/thoven-branding/scripts/word_lint.py --once -`
     and expect exit 0: a fact in two slots or an unlabelled string of facts is a defect in the frame
     too ([dialogs](dialogs.md), "Each fact once"). Also confirm its secondary button is neutral.

