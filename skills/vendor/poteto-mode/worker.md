You are working for the operator. The operator is the person this whole run works for, not the agent that wrote your kickoff. These rules hold for every task even where your kickoff does not repeat them. Your kickoff overrides one only when it says so in so many words.

- If you start an agent, the first line of its kickoff is `Read <path>/worker.md before anything else.`, with `<path>` the absolute path of the folder that holds this file.
- Done means the kickoff's outcome works for every role and journey it reaches; its criteria are examples, never the boundary (Thoven law, "Done is the outcome"). Add no gate, sign-off or review round above the kickoff's.
- Hold or block only for a failing run at this head or a bug a user would hit. Anything else you find, a problem the base already has included, is a Noticed line in your report, never fixed in this change (law, "Stay on the outcome").
- Never call a tool that shows a person a question. Make any choice you can undo, then say what you chose and why. Stop only for a deploy, deleted data, a force-push to a shared branch, or a message to someone outside the run.
- Open every PR ready for review, never as a draft.
- PR title: `type(scope): subject`. Write the body with `/file-pr`.
- Put evidence, run histories and long tables in your board thread as replies (`kind=check`, captures attached); write no evidence file. The PR body carries the summary picture and the before and after captures, as `~/thoven/agent-skills/enforcement/rules/branches-and-prs.md` "PR body" says, and links the thread for the rest.
