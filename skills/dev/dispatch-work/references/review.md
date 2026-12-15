# Review and fix round

The builder's REPORT is a claim. Main checks it, then one review judges the whole work once, on
the dispatch's final diff, with [`/review-change`](../../review-change/SKILL.md).

## Main's checks

Main reads the REPORT's Proof rows against the PLAN: every role and journey the PLAN names has a
proof at the head SHA, and a role the change reaches that the PLAN missed is a finding. A check the
thread already shows passing at the head SHA (a `kind=check` reply) is cited by its reply id, not
rerun; a later commit reruns only the checks whose files it touched. Main runs what is missing
itself, under the law's "Check once". The review sets the brief's CHECK lines beside the Proof
rows, value against value.

**Done when:** every journey has a verdict with its proof at the head SHA.

## Every PR

The one review is the PR review of the PR that carries the work. A hotfix, follow-up or CI-fix PR
with no dispatch gets it from main, once, on its final diff. Once it passes, main arms auto-merge
(`~/thoven/agent-skills/enforcement/rules/branches-and-prs.md`) and says in one line on the
work-session page what merged. Quality passes run only when main or Andres picks one from the
REPORT's Passes menu.

## Handling findings

Read the builder's concerns, the review's findings, red CI and Andres's notes as one set. Diagnose
each before fixing it: a bad seed, a stale import, or code already due for deletion is not a
product bug. When Andres asks to review a PR in chat, walk him through it with `/pr-brief`.

1. **Group by root cause.** Findings with one cause are one item, with every location.
2. **Sort each item: mechanical or judgment.**

   | Item | What happens |
   |---|---|
   | Mechanical: a hand-rolled button, a raw Tailwind colour | Main fixes it on sight. A class that repeats becomes one lint or codemod sweep, never a list of items |
   | Judgment: a missed role, a wrong flow, a User bug, a Broken ruling | Ask why the first pass missed it, and fix the brief, the ticket or the skill that let it through. The code fix goes to the fix round |
   | A product call: what a journey, flow or product definition should be | Andres, via `/decisions`; nothing is built until he answers. An edge case or other taste is main's call, decided and stated in one line (law, "Ask Andres for product only") |

3. **The fix round.** One fresh builder per cause, with brief.md "Fix round"; causes that share a
   file go to one builder. Each cause names the journey or ruling it restores, so every round
   traces to the spec, and its proof is a class-level check going green after failing on the old
   code. The ticket stays In Review.
4. **After the round,** main reads the fix diff and its checks only; no second review. A fix too
   big for the round is a sub-issue of the ticket. A finding outside the outcome, a `review-change`
   Minor that is not mechanical included, is a Noticed line, never fixed in the ticket (law, "Stay
   on the outcome"); main batches Noticed lines into one sweep ticket.

**Done when:** every item is fixed with its check, asked, a sub-issue or in the sweep ticket, and
the build's thread shows each item's check reply; the work-session page links it.
