---
name: design-research
description: Fetches external brand assets, UI patterns, and tagged screen flows from Mobbin (600k+ app screens) or Context.dev (any public website). Use when you need to study competitor UI ("how does Duolingo do streaks"), match an integration partner's visual style ("daily.co overlay"), pull design system specs ("shadcn buttons"), or hunt for tagged patterns ("checkout flows in fintech apps"). Trigger on "/design-research [target]", "how does X do Y", "I wonder how X does Y", "reference X's style", or when a design needs an outside reference.
---

# Design research

Pulls screens, flows and brand data from outside products, judges each against Thoven's brand, and builds the reference board a design starts from.

## Pitfalls

- Start inspiration research from Andres's reference images and frontend `DESIGN.md` "Feel", put his picks on the board first, and open and judge every pulled image against them before keeping it. (LEARNINGS 2026-10-09)
- Keep every variant of a surface in one hue, amber first; vary layering, contrast, layout, copy and details, and make hue a later pass. (LEARNINGS 2026-10-09)
- When the design work is a dump of UI cuts and moves, skip research and edit the components directly, one commit per dump section, with no engineering steps added. (LEARNINGS 2026-09-03)

## Backends

| Backend | Best for | Tools |
|---|---|---|
| **Mobbin** | Tagged screens, flows and website sections from real apps: a named app, a UI element, an action (onboarding, checkout) or visible text | The Mobbin plugin's `search_screens`, `search_flows` and `search_sections`. Load the `mobbin:search` skill before the first search |
| **Context.dev** | Brand colours, fonts, page markdown and screenshots from any public URL: design systems, integration partners, marketing sites | `mcp__context_dev_api__*` (`enforcement/config/mcp.json`). On `401 credits depleted`, capture with WebFetch or `agent-browser` |

A named app or a screen or flow concept goes to Mobbin; a URL, domain or design system goes to Context.dev. An ambiguous target gets one question before any fetch. Several targets run one after another, each result printed before the next fetch.

```
/design-research how does Calm do daily streaks    → Mobbin (app + screen concept)
/design-research checkout flows in fintech         → Mobbin (broad pattern)
/design-research daily.co video overlay UI         → Context.dev (URL/site)
/design-research shadcn button and form patterns   → Context.dev (design system)
```

## Output

Each result prints inline. A Mobbin result carries a brand verdict (`✅ / ⚠️ / ❌`) judged against frontend `DESIGN.md` "Feel" and "Anti-patterns we reject"; a Context.dev result keeps its own schema.

```
★ Design Reference: Calm — Daily Streak Panel
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SOURCE  Mobbin · app=Calm · screen=<mobbin_url> · flow=onboarding-day-3
COLORS  #1B3A5C / #FFFFFF / #FFD53D

PATTERN OBSERVED
  • Streak counter as oversized numeral, breath-glow animation
  • Below-the-fold "Don't break the chain" copy

BRAND VERDICT  ⚠️ Partial fit
  ✅ Oversized numeral + glow — matches Thoven's playful 3D depth
  ⚠️ Cool blue palette — needs transformation to amber-500/amber-100
  ❌ Modal-style dark backdrop — Thoven uses spring panels, no backdrop

THOVEN TRANSFORMATION (only when the verdict is ⚠️ or ❌)
  • Replace blue (#1B3A5C) → amber-500 + amber-50 background
  • Drop modal backdrop, render as floating panel with spring(500/35/0.6)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[ Pin as anchor for "<feature>"? Reply "pin" or "skip" ]
```

## Pinning

Nothing is written until Andres pins a result. A pin goes on the Project's board and is appended to the frontend's `docs/superpowers/anchors/<feature>-anchors.md` in the shape of [anchor-template.md](references/anchor-template.md), with its image downloaded from the result's `image_url` (Mobbin URLs expire after 30 days) to `docs/superpowers/anchors/img/<feature>/<screen-id>.png`. The feature slug is the Linear parent's feature in kebab case; with none, ask with a default.

**Done when** each target has a result block, and each pin is on the board and in the anchors file.
