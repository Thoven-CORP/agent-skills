---
name: compose-screen
description: >-
  Designs the whole screen before its parts, and keeps it quiet by deciding what leads, what sits together and what is taken away. Use whenever a screen, popup, panel, card, component or flow is designed, redesigned, rethought or simplified, when one reads as busy, noisy, cluttered, stacked or "Frankenstein", and before one is briefed, drawn or built, even when the ask only says "design", "mock up" or "build".
---

# Compose screen

Frankenstein screens are made of reasonable decisions. Each component gets a border, a highlight, a heading size and an animation that make sense while you look at that component. Put six of them on one screen and everything asks to be noticed. So design the screen, and judge each part by what it does to the screen.

You will want to add: a card to hold it, a line to divide it, a label to explain it, a second cue in case the first was missed. Read that urge as news that the layout has not done its job yet. The better move is usually to take something away and let position, space and size say it.

## How to think

**Space before containers.** Can words and space do it? Then use no container. Closeness groups things, distance separates them, and alignment or a step in type size does most of the rest. A box says "this is a separate object", so a box inside a box says it about something that is not. When a group needs more than space, a column, a row or a plain list usually carries it before a card does.

**Lines with a reason.** A border earns its place when you can say what it tells the person. A hairline between sections or a dot between facts mostly covers for a grouping nobody decided: fix the grouping, or write the sentence.

**Few voices in the type.** Every new size, weight or colour claims "this matters differently". A screen has room for a few such claims.

**One cue for one thing.** A picked tile can sink, grow, animate, change its face and change its label's colour. One of those says "picked", and the rest is noise. Choose the cue that reads best, including without colour, then use that same cue for that same meaning across the screen. Press, hover, movement and highlight are one shared language, already set in frontend `DESIGN.md` "Controls" and "Motion".

**Paint once.** Rings, tints, shadows, badges and highlights all spend the same attention. When a part already carries one, a new one replaces it.

**Quiet makes the lead.** The main thing stands out because the rest is calm. Before making it louder, make its neighbours quieter.

## Working through a screen

1. **Know what stays.** Walk the live flow. The shipped screen that can hold the change keeps it. A layout is settled only when Andres picked it; a prototype or a ticket picture is an idea. For a flow, settle the layout on its two hardest screens, then build the rest on it.
2. **Decide what leads.** Say who opens this and the one thing they came to finish. Say everything once: a choice and its recap, or a title and its subtitle, are one thing. Something new that nobody asked for is a question for Andres.
3. **Lay out the whole screen in grey**, with the real words, on a phone and on a desktop, before any component is named. It works when the order still reads with the words blurred.
4. **Fill it plainly, then take away.** Choose by what changes. Switching sections uses `UnderlineTabs`. Filtering one list uses a filter control. See `DESIGN.md` under Controls. When one does not fit, change the part and keep the screen; an old part in the code is not a precedent (`DESIGN.md` "Still building this system"). Then use the rendered screen: press things, open things, pick things. Wherever two cues tell the person the same thing, remove one.

When the work is a single component, judge it on the busiest screen it lives on, never alone on a blank page.

A brief for another agent carries the grey layout, what leads and Andres's own words, never a list of parts. Work in the medium he named, and build all of it.

**Done when** the lead is the first thing you notice on the rendered screen, in every state, and taking away anything more would lose meaning. The reply shows the screen and says what you removed.
