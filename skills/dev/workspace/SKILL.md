---
name: workspace
description: >-
  Linear lifecycle for a Thoven Project. Use when Andres rules mid-session
  ("make it the accordion", "library indigo", "max 5"), when a grill or spec
  session ends, when he asks to update the docs, the Project description, the
  Project status, or a Project Update, or when he asks what
  is next, to capture or close work, to log a session, or when your own turn ends with a still-open or left-alone list. Read the Project live through the Linear MCP before proposing a lifecycle write.
---

# Workspace

`$workspace` is a pure reader until the user approves a disclosed write set. A dispatch event, a
confirmed grill decision, or a confirmed product brief approves its row under Fixed writes. It owns Project
orientation, Linear lifecycle, capture, close, and the Session Index. Its Activity is Project Updates
and issue comments. It does not perform semantic feature reconciliation.

Board cleanup, which lines tickets up with their pull requests, branches and worktrees, is [`workspace-sweep`](../workspace-sweep/SKILL.md).

## Pitfalls

- When Andres describes a problem and asks for a ticket, write it with what is known and the candidates named as candidates; investigate or grill only when he asks. (LEARNINGS 2026-09-03)
- Fix a finding in its round, or write it to Linear in the same turn as a sub-issue of its ticket when it is too big for one, including when a triage skill is refused (law, "Own what you find"); a `Follow-up` or `Tech debt` ticket waits for Andres's yes (WORKFLOW.md, "Follow-ups"). Close a done or stale ticket with one evidence line instead of moving it. (LEARNINGS 2026-09-29, 2026-11-12, 2026-11-23, 2026-12-03)
- After every merge or promote, check the Project's open tickets against the merged diff by id and file path, and put each one it fixed into the write set with its SHA in the same turn; say how each review finding was settled: fixed, a sub-issue, or asked. (LEARNINGS 2026-09-29)
- Close a research ticket once its findings are build tickets, and cancel the tickets the research made stale. (LEARNINGS 2026-10-03)
- When an issue has no `Writes to:` line, write the spec into its Linear description below Andres's text with `Writes to: this ticket`, through `save_issue` patch ops, then check its embeds survived. (LEARNINGS 2026-10-03)
- While Andres holds writes, keep the held list in a file in the session's scratchpad, which survives compaction, and show it to him when the hold lifts. A design ticket's exit criteria point at its Paper page. (LEARNINGS 2026-12-03)

## Project setup and live context

For a new Project or a proposed change to its brief, approach or sources, use `$linear-project`.
Read the live [Project setup standard](https://linear.app/thoven/document/project-setup-standard-62e01c7c4f53)
for those choices; it supersedes older setup assumptions in `references/WORKFLOW.md`.

Before ongoing work, read the Project live through the Linear MCP: `get_project` (the brief),
`list_documents` and `get_document` (the Spec, Architecture and Session Index bodies, and any linked authoritative source),
`list_issues` on the Project (native milestones and issues), and `get_status_updates` (the latest Project Update). A link
alone is not a read. Surface unavailable context explicitly. Maintain current Project purpose, scope and approach in the
brief, field values and work status natively, and meaningful progress, risks and handoffs in Project Updates within the
approved write set. When posting an Update, supply its health indicator. If the connected tool requires the lead
to post the first Update, use a known resolved lead or report the gap; do not invent an owner.
A build's receipts are its board-thread replies (dispatch-work, THV-2217).

## Writing to Linear

Each kind of writing has one home. Write it there; everywhere else links to it. How a doc is written is [`references/writing-standard.md`](references/writing-standard.md), which holds the rules, the vocabulary, the status line and the Session Index entry shape.

| Kind | Home | Read by |
|---|---|---|
| Current truth: the goal and why, what each screen shows and does, its rules and design source | The Project's Spec document | Builders, reviewers, Andres |
| How it is built: shape, units, data, payload fields, modules by path, the seam between the repos | The Project's Architecture document | Builders, reviewers |
| Sessions: one entry per session with its type, TL;DR, artifacts and local transcript path | The Project's Session Index document | Main and grills, before asking again |
| One unit of work | The issue, from the Build ticket template (Work item for other work). The builder's brief is the issue plus its Workflow, copied verbatim but for its Main steps | The builder |
| Where the Project stands | The description's first block, "Where we are": 200 words at most | Andres |
| Purpose, scope, approach, sources of truth | The Project description, through `$linear-project` | Everyone |
| Progress, risk, handoff, next step | A Project Update with health (WORKFLOW.md, "Project Update") | Andres |
| A status event | An issue comment | |
| Design exploration | tldraw or Paper. The accepted frame holds the design pick; the Spec gains a line only for its principle or reason | |

A Spec, Architecture or Plan doc is written as its Project needs it, to the writing standard; no template applies. The Session Index is one Project document that replaces the Log. A ticket is written from its template (`get_template`; the connector cannot apply one, so save its content as the issue text and fill every bracketed line).

| Page | Limit |
|---|---|
| Spec | 3,000 words |
| Architecture | 3,000 words |
| Build ticket | 400 words, 3 to 10 exit criteria |

- **At the limit, consolidate, then add.** Merge the lines that state one rule. Cut what a frame or the code shows (writing standard, "Add a line, cut a line"). Then write the new line. A page that still cannot fit is two Projects or two milestones, and that is a question for Andres.
- The size counter reports each page's count after a save.

## Ruling

When Andres decides something, or a grill or spec session ends, write the decision before the next task. This pass does not wait for capture, close, or the Session Index.

1. A design pick lands as the "Design exploration" row says. Any other decision: edit the Spec or Architecture line it changes, in place, so it states the new current truth in plain product words, with no name or date. Delete the sentences it replaces.
2. Read back the edited line, with the size counter's line for each page when the counter prints one. Say the edited heading in one line.
3. A decision that a listed item is not a defect strikes it in the same pass, wherever it is listed: an issue's checklist, and its title when the title names it. The struck line reads `~~item~~ Struck <date>: not an issue. Do not reopen.` A struck item is settled; a status or remaining-work list leaves it out. (2026-11-12: THV-1469 kept two settled contrast items as open boxes, and a session read them back as open work.)

## Session Index

At the end of a session, or on a `log` ask, add one entry to the Project's Session Index, in the shape the writing standard gives ("Session Index entry"): type, TL;DR, artifacts, transcript path. Create the document with `save_document` when the Project has none; start it with the status line `Active`. An entry holds no verbatim quote and no paraphrased decision, because a decision is an edited Spec or Architecture line (Ruling).

## Recipe

1. Resolve the current Linear Project from the named issue, session context, or cwd. If those disagree, report the
   contradiction; do not guess. A local folder, `STATE.md`, `PRD.md`, or `CONTINUE_HERE.md` is optional. Use
   `$linear-project` for genuinely missing or changed Project setup, not to manufacture local prerequisites. An
   inaccessible required Linear source is unknown: name it and continue only work that does not depend on it.
2. Read the Project live: `get_project`, `list_documents` then `get_document` for the Spec, Architecture and Session
   Index, `list_issues` on the Project, and `get_status_updates`. A failed read is unknown, and so is an empty issue
   list for a Project with open issues; say it in the reply and never infer it from local prose. Check the issues
   against the code on `main` and `git log`; code on `main` outranks a doc (law, "Authority").
3. For `orient` or bare invocation, read all of it, and list every ticket (Done and Canceled included) only when Andres
   asks. Then run one mem0 search (`search_memories`, query: the Project name and the next issue id). It is recall,
   not record. The reply holds to `andres-mode`'s eight-line status pitfall: one ASCII flow per parent in product
   words, ending in its status (`Guards ── built ── reviewed ── fixed ── IN REVIEW`), then what waits on him. A ticket
   id appears only where he must act.
4. For capture, close, or the Session Index, mine first, then show one exact Project-scoped write set. List every
   decision and status change in this session, including a recalled one from step 3. Mark each one written, amended,
   missing, or contradicted against the Spec and Architecture. Each missing one is a write-set entry. A decision already
   written by the Ruling section stays marked written. Then give every open Project ticket outside the write set one
   row: fixed, superseded or still valid, with one evidence line (a SHA, a PR, the change that replaced it); a fixed or
   superseded one joins the write set. Apply only after approval, serially. Re-read the Project and report the
   before and after open-issue count per Project.

## Fixed writes

`update THV-n <event> [THV-m <event> ...]` is the write. The event approves its row. Apply it in the same turn. The reply is the read-back. A write outside this table goes through the Recipe.

| Event | Write |
|---|---|
| `started` | `node tools/set-status.js "In Progress" THV-n`, plus its parent when the parent reads Todo or Backlog. Fires for main-session work with Andres too, not only a dispatched subagent |
| `pr <number>` | Linear sets In Review when the PR opens. Read the status back; when it still reads In Progress, run `set-status.js "In Review" THV-n`. Then one comment: `PR #<number> opened` |
| `report <STATUS>` | One comment: the report's status line and its Eval rows, nothing else, copied from the builder's `kind=report` reply in its board thread (`vb read <thread id>`), with the reply id |
| `merged <number>` | Read back every ticket the PR names: in its title, branch, body and Linear attachment. Linear sets Merged (into an integration branch) or Done (into `main`); a ticket that reads lower moves with `set-status.js` in the same turn, after WORKFLOW.md's Gotcha "A parent that closes" (list its children; say when the save will close a parent). Then one comment: `Merged #<number>`. List the other open tickets the merge may close; moving them needs the Recipe |
| `grill` | Ruling, steps 1–2. Comment on THV-n with links to the edited headings. |
| `brief` | Ruling, steps 1–2, for each settled choice. A Project Update links the edited headings. The slot map stays on the design board the Spec section links. |

A `started`, `pr`, `report`, or `merged` row that also carries a decision runs Ruling steps 1–2 and posts a Project Update that links the edited headings.

When the issue is already at or past the target state, report that state and leave it. Reply with one line per issue, the state `set-status.js` read back, and stop.

## Completion

The main session has read the Project live and can account for every unknown and contradiction. A write operation is
complete only when the approved writes are applied and the Project has been read again. A dispatch update is complete
when every issue in it has its read-back line. A content write is complete when a read-back shows each mined decision
stated in its Spec or Architecture section. The write's Linear comment or Project Update ends with one line naming the
surfaces touched and the surfaces checked and left unchanged; the chat reply leaves it out. A re-read of the Project does
not prove the text of a document, a description, a comment, or a Project Update.

## Compatibility

Linear holds current briefs, accepted decisions, status and handoffs. Existing local state,
runbooks, plans and historical documents remain useful linked context; preserve them. Do not
scaffold, bulk-migrate or delete them to orient a session. tldraw and Paper support design and
brainstorming; record accepted decisions in Linear. A design file becomes relevant when the
Linear task names it, not because every machine must have every board.

For a cross-machine handoff, use [handoff.md](references/handoff.md). For a requested check on the
mini from saved MacBook changes, use [run-on-mini](../run-on-mini/SKILL.md).

For a reviewed remote-development release, read [remote-install.md](references/remote-install.md)
before publishing or installing the selected skills.
