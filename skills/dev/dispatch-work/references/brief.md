# The brief

The brief is the ticket plus its Workflow, copied verbatim but for its Main steps, which main runs after the REPORT; it adds where the builder works and how it reports. Main posts
the filled brief as the root of the build's thread on the team board (THV-2217), and the thread is
the build's one log: brief, claims, check results, questions, evidence and REPORT. No brief, state,
report or evidence file is written anywhere.

Fill each `<<…>>` slot on one line, writing `none` where nothing applies. The brief is a post, so it
holds no user data, as standing.md "The thread" says for every post.

## Post it

```bash
vb() { npx -y @vercel/board@0.75.0 "$@" --scope andres-3203s-projects; }
vb post builds --file <filled brief> --as main --label ticket=THV-<<id>> --label status=building --json
```

The `--file` is a scratch file under the session's scratchpad, deleted once posted. Keep the
`message.id` the post prints: it is the thread.

## The brief

```text
THV-<<id>> "<<ticket title>>", workflow <<the ticket's Blocks line>>.

TICKET    Read THV-<<id>> in Linear now, and again whenever main says it changed. Build its What to
          build from its Build from links, to its Outcome; read the code in the files you touch first, and a Build from
          link that conflicts with that code is a question to main (law, "Authority"), not a build target; change nothing its Leave alone names. Its Exit
          criteria are your eval: done is every criterion measured true as it says.
WHERE     Repo <<absolute path>>, branch <<branch>>, base <<sha>>.
          Paired: <<the other repo's path, branch and base, or none>>.
          Others in this tree: <<each builder and the paths it owns, or none>>.
SERVER    Main's running dev server: <<its URL, or none>>.
KNOWN     <<commits and interfaces from earlier tickets this one builds on, by SHA and path, or none>>
RESUME    <<the fix-round line, or none>>
STANDING  Read ~/.agents/skills/dispatch-work/references/standing.md now and follow it.

WORKFLOW  Load each skill below with the Skill tool at its step, and meet its done line.
<<the ticket's Workflow section, copied word for word, without its Main steps>>

CHECK     One line per exit criterion, from the Workflow's Checks: the command or route and the value
          it must return. Measure each once, at the head SHA.
<<each Check line, copied from the Workflow>>

LOG       This thread is your log, kept as standing.md "The thread" says.

ASK       Only when blocked on what only main or Andres can answer: reply in this thread with
          --label kind=question, "the question, the options, your default", tell main the reply's
          id with SendMessage when you have it, and keep building what it does not touch.

PROBLEM   When the task or its environment is broken (a file the brief names is missing, a
          credential or permission is refused, a tool fails or hangs without an error, a check
          cannot run): reply --label kind=problem with the command, its output and what it
          blocks, tell main the id with SendMessage, and keep building what it does not touch.
          When the board itself refuses, put the same in your final message. Main fixes these;
          a workaround you invent hides them.

REPORT    The last reply in this thread, --label kind=report, once the whole dispatch is built or
          you are blocked:
  Status    DONE, DONE_WITH_CONCERNS, NEEDS_CONTEXT or BLOCKED, then THV-<<id>> and one line
  Eval      one row per exit criterion: met or not, with its measurement (command, host and
            result line, or file:line; a capture only when the criterion names one, attached)
  Skills    one row per skill in the Workflow's Steps and Moments: loaded or not, and whether its
            done line held
  Checks    each CHECK line with the value measured at the head SHA, then each command
            standing.md names, with its result line and the SHA it ran at, or the id of the
            check reply that holds it
  Commits   SHAs and git diff --stat against base
  Rulings   what you decided that the ticket did not, and why
  Noticed   one line per problem outside this ticket, with file:line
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

A fresh builder gets a new thread whose brief is the same, with the WORKFLOW narrowed to the blocks the
items touch and the CHECK lines to the items, and with RESUME:
`Fix round. Base <<sha>>. Earlier thread <<message id>>. Items: <<each root cause, its locations, and the class-level check that fails on the old code>>.`
Each item is an exit criterion for the round, measured by its check going green.
