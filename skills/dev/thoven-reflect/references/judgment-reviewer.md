**Lens: judgment.** Name the durable principle behind each incident, the one that saves a future session real time.

Scan for:
- The same correction across different sessions or days. Count the sessions.
- Preferences and workflow patterns Andres states while correcting.
- Decisions and their reasoning that a later session lacked.
- Manual steps Andres keeps asking for that a skill step could own.

**Builds.** Measure every build dispatched in the window from its thread on the board's `builds` channel: `vb read builds -n 200` lists the threads, `vb read <id>` reads one, and `vb` is defined in `dispatch-work/references/brief.md`. For each ticket count:
- Roles missed: the roles and journeys the builder's plan (its first reply) named, against the roles the diff's code paths reach (parent, adult learner, student, teacher; `journey-map/references/roster.md`), from `git diff --stat <base>..<head>` on the REPORT's commits.
- Fix rounds: the threads after the first with the same `ticket=` label.
- Tangents: problems outside the outcome, Noticed or not, fixed inside the ticket.
- Missed-X corrections: Andres telling main or the build "you missed X", from the digest and the ticket's main session.
- Report shape: whether the REPORT follows brief.md's REPORT, goal first through the quality-pass menu, with evidence labelled measured, inferred or guess.

Return one row per ticket with these five counts, then a finding in the common format for each pattern seen on two or more tickets.
