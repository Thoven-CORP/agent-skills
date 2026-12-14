---
name: domain-modeling
description: Build and sharpen Thoven's domain model. Use when a term is new, vague or used two ways, when editing a CONTEXT.md, CONTEXT-MAP.md or the product lexicon, or when recording or editing an ADR.
---

# Domain Modeling

Actively build and sharpen the domain model as you design: challenge terms, invent edge-case scenarios, and write each resolved term and decision down the moment it settles. Reading the language for vocabulary is a habit any skill has; this skill is for changing the model.

## Where the model lives

Start at `~/thoven/CONTEXT-MAP.md`. It lists Thoven's contexts, how they relate, and the words that collide between them. Each context is one file:

| Context | File |
| --- | --- |
| Work-Tracking | `~/.agents/skills/workspace/references/writing-standard.md` (doc words: Rule, Invariant, Decision, Slice, Active, Shipped, Session) |
| Frontend Product | `~/thoven/frontend/CONTEXT.md` |
| Product Vocabulary | `~/thoven/frontend/design/lexicon/LEXICON.md` (wins for any word a user sees) |
| Backend contexts | listed in `~/thoven/backend/CONTEXT-MAP.md`, each a `CONTEXT.md` under `backend/docs/` |

Pick the context the topic belongs to from the map; when the topic spans two, name both and the relationship the map gives them. In a worktree, edit the worktree's copy of the repo file.

[GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md) is the entry format, read with Thoven's names: its `GLOSSARY.md` is a context's `CONTEXT.md` (its `## Language` section) and its `GLOSSARY-MAP.md` is a `CONTEXT-MAP.md`. A new context gets a `CONTEXT.md` and a line in its repo's map, and in `~/thoven/CONTEXT-MAP.md` when it spans both repos. A word that collides across contexts gets a row in the map's "Known collisions" table.

ADRs live in each repo's `docs/adr/` (backend has 0001 onward; frontend creates its folder with its first ADR), in [ADR-FORMAT.md](./ADR-FORMAT.md). A decision that spans both repos goes in the Linear Project's Architecture document instead (`~/thoven/CLAUDE.md`, "A feature spans both repos").

## During the session

### Challenge against the language

When the user uses a term that conflicts with the context's language, call it out at once: "CONTEXT.md defines 'Marketplace profile' as X, but you seem to mean Y. Which is it?"

### Sharpen fuzzy language

When a term is vague or overloaded, propose a precise canonical one: "By 'class', do you mean a Group or an enrollment? Those are different things."

### Discuss concrete scenarios

Stress-test relationships with specific scenarios that probe the edges and force a precise boundary between two concepts.

### Cross-reference with code

When the user states how something works, check whether the code agrees, and surface a contradiction: "The code cancels the whole package, but you just said one lesson can be cancelled. Which is right?"

### Update the context file inline

When a term resolves, write it into that context's file right there, in the GLOSSARY-FORMAT entry shape. The file holds language only: no implementation details, specs or scratch notes. A rename that the code has not caught up with is noted on the entry, as `frontend/CONTEXT.md` does for Marketplace profile.

### Offer ADRs sparingly

Offer an ADR only when all three are true:

1. **Hard to reverse**: changing your mind later costs something real.
2. **Surprising without context**: a future reader will wonder why it was done this way.
3. **The result of a real trade-off**: there were genuine alternatives and one was picked for specific reasons.

If any is missing, skip the ADR.
