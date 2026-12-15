# Writing standard

The one home for how a Thoven Project doc (Spec, Architecture, Plan, Session Index) is written. Read it before every doc write. Built from `~/.agents/skills/writing-for-agents/SKILL.md` (the lens for each line), `~/.agents/skills/technical-writing/SKILL.md` (sentences), `~/.agents/skills/domain-modeling/SKILL.md` and the frontend Lexicon `design/lexicon/LEXICON.md` (nouns); they hold the detail, this file holds only what Thoven adds. Which source wins when they disagree is the law's "Authority".

```mermaid
flowchart LR
  Chat[Session] -->|TL;DR, artifacts, transcript path| SI[Session Index]
  Chat -->|Rule, Invariant, Decision, Term| Doc[Spec or Architecture, overwritten in place]
  Doc -->|links| Issues[Linear issues, read live]
```

## Rules

- **Work-agnostic.** A doc says what is true of the product or the code now. It never says what a session did, who asked, or what changed.
- **Information-dense.** One fact per line, no retelling, no warm-up. A line a reader could rebuild from the code on `main` or from a frame is cut.
- **Edit in place.** The rule is overwrite instead of append: a changed fact replaces its old line in the same edit; Linear's version history keeps the old text.
- **One home per fact.** Every other page links to it.
- **Plain words.** Present tense, one thought per sentence, the real screen, file or field name, one name per thing.
- **Lexicon nouns.** Product nouns come from the Lexicon; a new or doubled-up word goes through `domain-modeling`.
- **Diagram first.** A Mermaid diagram or chart leads each page; prose explains it (andres-mode, "Documents default to visual").

## Status line

The first line of every Project doc is `Active`, or `Shipped on <date> at <main SHA>`. A Shipped doc is frozen: later work goes in a new doc.

## No attribution

A line in an Active doc is settled; it carries no name, date or "ruled". The Session Index holds the date and the history.

## Vocabulary

One meaning per word.

| Word | Means | Lives in |
|---|---|---|
| Rule | What the product does; Andres changes it | Spec |
| Invariant | A rule with a check that fails when it breaks, named by that check. A rule without a check is a Rule | Spec |
| Decision | A choice between real alternatives with its reason, kept only when it is hard to reverse, surprising, and a real trade-off | Spec or Architecture |
| Term | A product noun | Lexicon or a CONTEXT file |
| Shape | Modules, data and contract | Architecture |
| Slice | One journey, built end to end through both repos | Plan, then tickets |
| Active, Shipped | A doc's status | The doc's first line |
| Session | Type, TL;DR, artifacts, transcript path | Session Index |

## Shape of each doc

Spec, Architecture and Plan docs have no fixed template. Each is written as its Project needs it, to the rules above.

## Add a line, cut a line

- **Add** a line only for a Rule, an Invariant, a Decision, a Term or a link.
- **Cut on sight:** anything main now states, history, attribution, a superseded line, a retelling of a frame, a copy of another doc.
- **Ids.** Rule ids (S1 and so on) stay only because tickets cite them. Decisions and journeys get none.

## Session Index entry

One entry per session, in the Project's Session Index document. Newest first.

- **Type:** Brainstorm, Planning or Execution.
- **TL;DR:** what the session did and where it ended, in a few sentences. No verbatim quotes, no paraphrased rulings: a ruling becomes an edited Spec or Architecture line.
- **Artifacts:** links to the docs, issues, PRs, frames and boards it made or changed.
- **Transcript:** the local path to its raw transcript. Transcripts stay local; the TL;DR is enough for Linear and cloud agents.

## Linear docs

- Link issues live; never copy their status into a doc.
- Tables are for lookup only.
- Agent detail goes in a collapsible section: `>>> Agent notes` on its own line, the detail, then `>>>` on its own line.
- Paper frames are linked, never described.
