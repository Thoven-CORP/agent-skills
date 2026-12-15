# The brief

The brief is the ticket plus its Workflow, without the Main steps main runs after the REPORT; it
adds where the builder works, its plan and how it reports. Main posts it as the root of the build's
thread on the team board, with no user data (standing.md, "The thread").

Fill each `<<…>>` slot on one line, writing `none` where nothing applies.

## Post it

```bash
vb() { npx -y @vercel/board@0.75.0 "$@" --scope andres-3203s-projects; }
vb post builds --file <filled brief> --as main --label ticket=THV-<<id>> --label status=building --json
```

The `--file` is a scratch file under the session's scratchpad, deleted once posted. Keep the
`message.id` the post prints: it is the thread.

## The brief

```text
THV-<<id>> "<<ticket title>>".

TICKET    Read THV-<<id>> in Linear now, and again whenever main says it changed. Done is its
          Outcome working for every role and journey the change reaches; its Exit criteria are
          examples of that outcome, never its boundary (law, "Done is the outcome"). Build What
          to build from its Build from links, reading the code you touch first; a link that
          conflicts with that code is a question to main (law, "Authority"). Change nothing
          Leave alone names.
WHERE     Repo <<absolute path>>, branch <<branch>>, base <<sha>>.
          Paired: <<the other repo's path, branch and base, or none>>.
          Others in this tree: <<each builder and the paths it owns, or none>>.
          Builds on: <<earlier commits and interfaces by SHA and path, or none>>.
SERVER    Main's running dev server: <<its URL, or none>>.
RESUME    <<the fix-round line, or none>>
STANDING  Read ~/.agents/skills/dispatch-work/references/standing.md now and follow it.

WORKFLOW  Load each skill below with the Skill tool at its step, and meet its done line.
<<the ticket's Workflow section, copied word for word, without its Main steps>>

CHECK     Each line measures one exit criterion. Run each once, at the head SHA.
<<each Check line, copied from the Workflow>>

PLAN      Your first reply, --label kind=plan, before you change any code:
  Goal       the outcome in your own words
  Reaches    each role and journey the change reaches, from the code and journey-map's roster
  Proof      how you will prove each one works (check-build, "Prove each journey")
  Lenses     each lens the change will fire (review-change, "Pick the lenses") and how the build
             meets its question; the review judges the diff by the same lenses
  Leaves out what you will not do, and why
          Tell main its id with SendMessage, then read code while main reads it. Before your
          first commit, read the thread: a main reply under the plan corrects it.

ASK       Only when blocked on what only main or Andres can answer: reply --label kind=question
          with the question, the options and your default, tell main its id with SendMessage, and
          keep building what it does not touch.

PROBLEM   When the task or its environment is broken (a file the brief names is missing, a
          credential or permission is refused, a tool fails or hangs without an error, a check
          cannot run): reply --label kind=problem with the command, its output and what it
          blocks, tell main the id with SendMessage, and keep building what it does not touch.
          When the board refuses, put it in your final message. A workaround you invent hides it.

REPORT    The last reply, --label kind=report, once the whole dispatch is built or you are blocked.
          Label each piece of evidence measured, inferred or guess.
  Status    DONE, DONE_WITH_CONCERNS, NEEDS_CONTEXT or BLOCKED, then THV-<<id>> and one line
  Goal      the outcome, in one line
  Built     what changed, the commit SHAs and git diff --stat against base
  Decisions each choice the ticket did not make, why, and the principle that changed it
  Proof     one row per role and journey: the proof, why it fits, and its result at the head
            SHA; then each CHECK line with its value; then the gate check reply ids
  Not done  what you did not build, and each check or Workflow skill you skipped, with why
  Noticed   one line per problem outside the outcome, with file:line; you fixed none of them
  Passes    which of deslop, simplify, interface-review or an architecture pass would pay off
            here, one line each, or none
  Problems  the id of each kind=problem reply, or none
          Your final message to main is the Status line and the report reply's id, nothing else.
```

## Launch prompt

The Agent call's prompt is four lines; the thread holds the rest:

```text
Read ~/.claude/skills/poteto-mode/worker.md before anything else.
Your brief is board thread <<message id>>. Read it with
vb() { npx -y @vercel/board@0.75.0 "$@" --scope andres-3203s-projects; }; vb read "<<message id>>"
If that read fails, stop: your final message is the command and its error.
```

## Fix round

One fresh builder per cause gets a new thread whose brief is the same, with the WORKFLOW narrowed
to the blocks the cause touches, the CHECK lines to its check, and RESUME:
`Fix round. Base <<sha>>. Earlier thread <<message id>>. Cause: <<the root cause, the journey or ruling it breaks, every location, and the class-level check that fails on the old code>>.`
The round is done when that check goes green. Its PLAN is one line: the cause and the fix.
