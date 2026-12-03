---
name: workspace
description: >-
  Linear lifecycle for a Thoven Project. Use when Andres rules mid-session
  ("make it the accordion", "library indigo", "max 5"), when a grill or spec
  session ends, when he asks to update the docs, the Project description, the
  Project status, or a Project Update, or when he asks where work stands, what
  is next, to capture or close work, to log a session, or when your own turn ends with a still-open or left-alone list. Read the Project snapshot before proposing a lifecycle write.
---

# Workspace

`$workspace` is a pure reader until the user approves a disclosed write set. A dispatch event, a
confirmed grill ruling, or a confirmed product brief approves its row under Fixed writes. It owns Project
orientation, Linear lifecycle, capture, close, and the derived Map. Its Activity is Project Updates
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

Before ongoing work, retrieve the current Project brief, relevant linked authoritative sources,
native milestones and issues, and latest Project Update. Read the sources themselves; a snapshot
of issues alone does not establish their content. Surface unavailable context explicitly. Maintain
current Project purpose, scope and approach in the brief, field values and work status natively,
and meaningful progress, risks and handoffs in Project Updates within the approved write set.
When posting an Update, supply its health indicator. If the connected tool requires the lead
to post the first Update, use a known resolved lead or report the gap; do not invent an owner.
A build's receipts are its board-thread replies (dispatch-work, THV-2217).

## Writing to Linear

Each kind of writing has one home. Write it there; everywhere else links to it.

| Kind | Home | Read by |
|---|---|---|
| Current truth: the goal and why, what each screen shows and does, its rules and design source | The Project's Spec document, from the Spec template | Builders, reviewers, Andres |
| How it is built: shape, units, data, payload fields, modules by path, the seam between the repos | The Project's Architecture document, from the Architecture template | Builders, reviewers |
| History: what we worked on, what he decided, what we brainstormed and turned down and why, paraphrased, and the chat it came from | The Project's Log document, from the Log template | Main and grills, before asking or ruling |
| One unit of work | The issue, from the Build ticket template (Work item for other work). The builder's brief is the issue plus its Workflow, copied verbatim but for its Main steps | The builder |
| Where the Project stands | The description's first block, "Where we are": 200 words at most | Andres |
| Purpose, scope, approach, sources of truth | The Project description, through `$linear-project` | Everyone |
| Progress, risk, handoff, next step | A Project Update with health (WORKFLOW.md, "Project Update") | Andres |
| A status event | An issue comment | |
| Design exploration | tldraw or Paper. The accepted frame holds the design pick; the Spec gains a line only for its principle or reason, and the Log keeps the exchange | |

The connector cannot apply a template. To make a Spec, Architecture or Log, read its template with `get_template`, save the content as the new document's first text, and fill every bracketed line. A template edit never changes a document already made.

### How to write a Project document

- **One page, one job.** The Spec states what is true now. The Architecture states where it lives in the code. The Log is a short paraphrased history, so a later session sees what was already worked on, decided and brainstormed instead of asking again; his raw words stay in the session transcript. A ticket says what to build and when it is done. A sentence of another kind moves to its own page.
- **One decision, one line, one home.** Every other page links to that line.
- **Every rule carries its reason** after "because". A reason several rules share is written once, on the area's "Why" line.
- **A Spec gives the why, never a retelling of the design.** It holds the guiding principles, the user stories, the decisions and the reason for each: the idea and the story that neither the design nor the Architecture can show. Nobody rebuilds a screen from the Spec, because the frame is the design. Write "these components swap the footer for a new Thoven primitive, in the design's colours", never "the button is orange and small". (Andres, 2026-11-18.)
- **Plain sentences.** Present tense. One thought per sentence. Say who does what. Write the real screen, file or field name, and keep one name per thing.
- **Picture first.** Each page leads with a Mermaid diagram or a chart, and the prose explains it, because Andres reads the picture before the words (`andres-mode`, "Documents default to visual").

| Page | Limit |
|---|---|
| Spec | 3,000 words |
| Architecture | 3,000 words |
| Log | 120 words an entry |
| Build ticket | 400 words, 3 to 10 exit criteria |

- **At the limit, consolidate, then add.** Merge the lines that state one decision. Cut what a frame or the code shows. Move reasoning to the Log. Then write the new line, and say in one line what you merged. A page that still cannot fit is two Projects or two milestones, and that is a question for Andres.
- The size counter reports each page's count after a save.

## Ruling

When Andres rules, or a grill or spec session ends, write the ruling before the next task. This pass does not wait for capture, close, or log.

1. A design pick lands as the "Design exploration" row says. Any other ruling: edit the Spec or Architecture line it changes, in place, so it states the new current truth. Delete the sentences it replaces; Linear's version history keeps the old text. A rule that came from chat is written in plain product words and links its Log entry, which carries the date he said yes (law, "Records").
2. Add one Log entry in the Log template's shape: Asked, Andres (his answer, paraphrased), Changed, Turned down, Reading only when needed, and Chat, which says where the exchange is. An entry you write on your own says Asked "unprompted" and has no Andres line.
3. Read back the edited line and the Log entry, with the size counter's line for each page when the counter prints one. Say the edited heading in one line.
4. A ruling that a listed item is not a defect strikes it in the same pass, wherever it is listed: an issue's checklist, and its title when the title names it. The struck line reads `~~item~~ Struck <date>: not an issue (Andres). Do not reopen.` A struck item is settled; a status or remaining-work list leaves it out. (2026-11-12: THV-1469 kept two ruled contrast items as open boxes, and a session read them back as open work.)

## Recipe

1. Read [`references/PROJECT_SNAPSHOT.md`](references/PROJECT_SNAPSHOT.md). Its source order,
   evidence states, and ownership rules are binding.
2. Resolve the current Linear Project from the named issue, session context, or cwd. If those
   disagree, report `CONTRADICTED`; do not guess. A local folder, `STATE.md`, `PRD.md`, or
   `CONTINUE_HERE.md` is optional. Resolve the Project and read its governing Linear content even
   when none of those files exists. Use `$linear-project` for genuinely missing or changed Project
   setup, not to manufacture local prerequisites. An inaccessible required Linear source is
   `UNKNOWN`; name that source and continue only work that does not depend on it.
3. Fetch the Project's issues through the Linear MCP connector that answers a read, save the
   response, and run `map.js` on it. The command, the input shape and the parser rules are in
   [`references/map-input.md`](references/map-input.md); read it before the first run in a session.
4. Account for every `BLOCKED`, `CONTRADICTED`, and `UNKNOWN` finding. Linear data that was never
   supplied is `ADVISORY linear-input` — fetch it through the MCP connector and re-run. A Linear
   fetch that was attempted and failed is `UNKNOWN`, and so is an empty ledger for a Project with
   open issues; say it in the reply. Neither is ever inferred from local prose.
5. For `orient` or bare invocation, the snapshot is working data: read all of it (Project and
   fingerprint, ticket ledger including Done and Canceled history, mechanical findings, completion
   claim, next issue or skill invocation), and print the full ledger only when Andres asks for it.
   Then run one mem0 search (`search_memories`, query: the Project name and the next issue id). It
   is recall, not record: it never changes the fingerprint or a finding. A recalled ruling with no
   Log entry is missing. Step 6 puts it in the write set. The reply holds to `andres-mode`'s
   eight-line status pitfall: one ASCII flow per parent in product words, ending in its status
   (`Guards ── built ── reviewed ── fixed ── IN REVIEW`), then what waits on him. A ticket id
   appears only where he must act.
6. For capture, close, or log, mine first, then show one exact Project-scoped write set. List every
   ruling and status change in this session, including a recalled ruling from step 5. Mark each one
   written, amended, missing, or contradicted against the Spec and the Log. Each missing one
   is a write-set entry. A ruling already written by the Ruling section stays marked written. Then
   give every open Project ticket outside the write set one row: fixed, superseded or still valid,
   with one evidence line (a SHA, a PR, the ruling that replaced it); a fixed or superseded one
   joins the write set. Apply
   only after approval, serially. Re-run the snapshot and report its new fingerprint and the
   before/after open-issue count per Project.

## Fixed writes

`update THV-n <event> [THV-m <event> ...]` is the write. The event approves its row. Apply it in the same turn. The reply is the read-back. A write outside this table goes through the Recipe.

| Event | Write |
|---|---|
| `started` | `node tools/set-status.js "In Progress" THV-n`, plus its parent when the parent reads Todo or Backlog. Fires for main-session work with Andres too, not only a dispatched subagent |
| `pr <number>` | Linear sets In Review when the PR opens. Read the status back; when it still reads In Progress, run `set-status.js "In Review" THV-n`. Then one comment: `PR #<number> opened` |
| `report <STATUS>` | One comment: the report's status line and its Eval rows, nothing else, copied from the builder's `kind=report` reply in its board thread (`vb read <thread id>`), with the reply id |
| `merged <number>` | Read back every ticket the PR names: in its title, branch, body and Linear attachment. Linear sets Merged (into an integration branch) or Done (into `main`); a ticket that reads lower moves with `set-status.js` in the same turn, after WORKFLOW.md's Gotcha "A parent that closes" (list its children; say when the save will close a parent). Then one comment: `Merged #<number>`. List the other open tickets the merge may close; moving them needs the Recipe |
| `grill` | Ruling, steps 1–3. Comment on THV-n with links to the edited headings. |
| `brief` | Ruling, steps 1–3, for each settled choice. A Project Update links the edited headings. The slot map stays on the design board the Spec section links. |

A `started`, `pr`, `report`, or `merged` row that also carries a ruling runs Ruling steps 1–3 and posts a Project Update that links the edited headings.

When the issue is already at or past the target state, report that state and leave it. Reply with one line per issue, the state `set-status.js` read back, and stop.

## Completion

The main session has read the snapshot fingerprint and can account for every mechanical blocker
and unknown. A write operation is complete only when the approved writes are applied and the
post-write snapshot has been read. A dispatch update is complete when every issue in it has its
read-back line. A content write is complete when a read-back shows each mined ruling stated in its Spec or Architecture section and its Log entry. The write's Linear comment or Project Update ends with one line naming the surfaces touched and
the surfaces checked and left unchanged; the chat reply leaves it out. A new snapshot fingerprint does not prove the text of a document, a
description, a comment, or a Project Update.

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
