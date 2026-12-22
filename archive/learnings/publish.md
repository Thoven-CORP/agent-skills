# Learnings — publish

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-03 — The release was tagged with no production walk

> reflect · 2026-12-03 · 34b5a095 · skill-gap · applied · seen 1

**What happened.** The qa-prod walker started while #819 was still in the merge queue, so it walked nothing. No one resumed it after the 00:37 promote, and the release was tagged without a verdict. The only production user check was main opening the popup once, signed out.
**Why.** Polling with a fixed timeout separated the walk from the promote, and publish had no step that started qa-product after the frontend went live.
**What changed.** Step 9 starts qa-product's production run after step 8 and waits for its report, and its Stop fires on a blocking group. A Pitfalls line holds the tag until it reports.

## 2026-12-03 — The deleted `test:ghost` harness left step 9 and the staging gates unrunnable

> reflect · 2026-12-03 · 34b5a095 · broken-rule · applied · seen 1

**What happened.** At 00:37 the release stalled: production.md step 9 and staging.md step 5 still ran `pnpm run test:ghost`, which frontend 447750cf5 deleted on 11-27. It moved again only when Andres said "Yes, tag it". `check-publish-checklist.py` printed "checklist matches sources" throughout.
**Why.** The frontend's `test:e2e` has one target, `production`, which is a local production build that the merge queue already runs. No frontend suite drives thoven.co or staging.thoven.co, so the step had no successor, and the checker compared names only.
**What changed.** Step 9 is the read-only database check, then qa-product's production run, with the same step and Stop names so the tick list still matches. Staging step 5 runs `staging-health.sh` in the harness's place. `check-publish-checklist.py` now resolves each `pnpm run <x>` against the frontend `package.json` at the ref (fix row in this run). The tick list's item text still describes the ghost harness and needs a frontend edit.

## 2026-12-03 — Straight through covers publish's commands, not the gates Andres ordered

> reflect · 2026-12-03 · 34b5a095 · broken-rule · applied · seen 1

**What happened.** At 21:12 Andres asked for a code review "before we publish". Main read "Straight through" as covering it, and the reviewers ran at 00:38, after the prod tag. They found a kid-name leak in teacher-facing writes and a 2.36 MB preload.
**Why.** The Straight through section lists its own stop conditions and says Andres's request is the go for every Stop. Nothing separated publish's Stops from a gate Andres had ordered earlier in the session.
**What changed.** Straight through's stop list: a gate Andres ordered in the session (a review, a QA pass) that has not run blocks the tag.

## 2026-12-03 — A preview deploy names its project by ID, never by `vercel link`

> reflect · 2026-12-03 · 34b5a095 · memory:project_vercel_cli_preview_for_visual_qa · tooling · applied · seen 2

**What happened.** Between 01:15 and 01:44, five `vercel link --yes` calls for arena previews dirtied `.gitignore`, `.env.local` and `.vercel` in a shared tree, and the Bash guard refused the undo. The memory note `project_vercel_cli_preview_for_visual_qa` (2026-10-02) had already recorded the same side effects.
**Why.** The memory note taught `vercel link` as the route to a preview, and publish named no other.
**What changed.** SKILL.md's Vercel rule: a preview deploy sets `VERCEL_PROJECT_ID` and `VERCEL_ORG_ID` in its environment, as `promote.sh` pins the project. The memory note now says the same.

## 2026-11-30 — Step 11 resolves the Sentry issues the release fixes

> reflect · 2026-11-30 · d1fe6a9e · skill-gap · applied · seen 7

**What happened.** Andres resolved shipped Sentry issues by hand after releases in d1fe6a9e ("note it deploys with the next /publish"), ba0d2e89 ("tag release … and resolve Sentry RUBY-RAILS-8V and 8X"), 3f13d556, 987d2f5d, 9853427d, 3225bbde and b2e8e5c1. The `sentry-debug-issue` patch says to resolve `inRelease` after `/publish`, but nothing performed it.
**Why.** Step 11 had no Sentry step, and neither did `debug`, `triage` or the third-party Sentry skills, which end at the PR.
**What changed.** production.md step 11: collect `Fixes <SENTRY-ID>` from the range's PR bodies, resolve each `inRelease` on the new release (reopening any already resolved first), and add a "Sentry resolved in release" Checks row. No new Stop or Done, so the tick list is unchanged.

## 2026-11-30 — The go-per-command flow held

> reflect · 2026-11-30 · 3f13d556 · success · applied · seen 2

**What happened.** Releases prod/2026-11-24-1 and -2 (3f13d556) ran with Andres answering "go" step by step and no correction, and the planning steps caught three out-of-memory Vercel production builds before any promote. Releases -3 and -4 (8b889f9b, 11-26), including a NOT NULL migration, passed every check with nothing redone.
**Why.** The route table, the checklist drift check, the Stops and the Checks table were followed as written.
**What changed.** Nothing; later edits keep the Stops, the route table and the Checks table.

## 2026-11-16 — A release goes from main straight to production

> Andres · 2026-11-16 · ruling · applied

**What happened.** Release prod/2026-11-16-4 needed a staging proof, but the mini's Render key returned 401 and the mini had no staging secrets, so the proof ran on the laptop path with no job probe. Andres: "skip staging on mini, and skip stagin in gernal striaght to production".
**Why.** Every promote took a staging hold, read staging's SHAs and waited on staging-green, so a broken staging host blocked each production release.
**What changed.** `promote.sh plan` pins each repo's `origin/main` tip and never reads or holds staging; `staging-hold.sh` and its test are gone. production.md step 3 is "CI is green on each SHA" (with "Stop: no run on the SHA"), and a risky bullet whose proof is "CI only" is a named gap. staging.md and the qa-flow release pass run only when Andres asks for staging.

## 2026-11-09 — Each changelog bullet carries its risk and its proof

> reflect · 2026-11-09 · d7e67eac, 489a6eae · skill-gap · applied · seen 2

**What happened.** Release prod/2026-11-09-1 shipped the purchase-expiry emails and browser-upload class materials on dogfood, `deploy:smoke` and the ghost harness, none of which exercised either feature. The bullets came from PR titles, and #445's two tables and three held migrations surfaced only when staging's controlled migrate refused them. Andres: "improve on the changelog and the actual smoke test, especially for larger features, and try to actually run more severe tests". On 2026-11-08 he had asked why publish could not run "its own smoke checks" and why he "did not see a list of the changelog changes".
**Why.** Step 1 asked for the user-noticed bullet only, and step 4 counted as a gap only "a gate that did not run", so a feature no gate touched could never be a gap.
**What changed.** Step 1: each bullet, built from the PR body and tickets, carries what users notice, its dogfood bucket, its migrations and its proof (PR tests, a qa-flow verdict link, or "staging gates only"). Step 4: a risky bullet with "staging gates only" is a named gap with an offered qa-flow release pass. No new Stop; straight through lists them in the report only.

## 2026-11-09 — Laptop mode is named, and its skipped probe is a Checks row

> reflect · 2026-11-09 · 0ce8fb7e, d7e67eac · broken-rule · applied · seen 2

**What happened.** The 2026-11-08 and 2026-11-09 releases ran with `STAGING_CONTROL=local` because the mini's Render key returned 401 for about 45 hours (THV-1682). "No job probe ran" went to stderr only, and the 11-09 Checks table said pass. Andres said publish had already been fixed to run on the Render and Vercel CLIs.
**Why.** staging.md said an unreachable mini blocks release work and never named the laptop path, so the "not run and why" rule in SKILL.md had nothing to attach to.
**What changed.** staging.md "Availability hold" names the laptop path and its Checks row "staging job probe: not run, local control", or a "Run code on staging" job result when the range touches jobs or mail.

## 2026-11-09 — release notes move to GitHub Releases; CHANGELOG.md is retired

**What happened.** After `prod/2026-11-09-1`, step 11 opened a docs-only PR to write the release's section into `CHANGELOG.md`. Andres asked why release notes still cost a PR.
**Why.** `main` takes changes only through a PR and the merge queue, so a file written at every release costs a PR and a queue run every release, on top of the merge conflicts that made PRs stop editing it.
**What changed.** Step 11 publishes the changelog list with `gh release create` on the `prod/` tag in each repo, and the Changelog sections and the Pitfalls line say so. Both repos' `CHANGELOG.md` became a pointer to Releases.

---

## 2026-11-05 — stopping or resuming a prod service waits for a quiet window and a pinned SHA

> reflect · 2026-11-05 · 01a19d6a · skill-gap · applied · seen 1

**What happened.** A Redis move stopped prod's API and worker in the middle of the day, and the Render resume built the newest commit instead of the SHA production ran.
**Why.** The skill covered promotes and rollbacks, not infrastructure changes that stop a service, and nothing said a resume rebuilds from the branch head.
**What changed.** Pitfalls line: a prod change that stops or resumes a service waits for a quiet window and Andres's go by name, then redeploys the pinned SHA explicitly.

## 2026-10-31: a straight-through path for hotfixes, and the changelog moves to the start

> session · 2026-10-31 · 16b02206 · request · applied · seen 2

**What happened.** On two 2026-10-30 promotes (`prod/2026-10-30-1` and `-2`), Andres said "skip my skill ceremony" and "same as last time, skip the ceremony". The skill's rule that a go given before a command covers nothing meant every Stop had to be talked past. Neither release ran the changelog check, which still sat in a Pitfalls line about checking "before promote".
**Why.** The skill had one production path, with a go at every Stop. A small hotfix has nothing for a human to decide between `plan` and `tag` unless something refuses or fails. The changelog check was a Pitfalls line, not a step, so it got skipped.
**What changed.**
- A "Straight through" section in `production-2.0.md`, routed from "hotfix", "skip the ceremony" and "straight through". It reads the release against the last tag, names the steps it needs, runs them without stopping, and stops only on a refusal, a failure that repeats on one rerun, an unexpected skip, or a Stop the read did not foresee.
- Step 1 now starts with the changelog check.
- The "go before the command covers nothing" rule names the straight-through path as its one exception.

## 2026-10-22 — hotfix PR first; owed backfills and changelog entries are release-plan steps

> reflect · 2026-10-22 · 01a151d4 · skill-gap · applied · seen 1

**What happened.** A production hotfix spent hours on local full gates and gate repairs while Andres said "we need this out"; another session opened the PR about 8.5 hours later. Production dogfood failed with "Meeting is full" because the THV-1348 room-capacity backfill, planned for after promote, was missing from the release plan. Production went live with five changelog entries missing ("So we are live now, is the changelogupdates?").
**Why.** Nothing put the PR ahead of the heavy gates on a hotfix, and the release plan was not built from the range's owed data steps or checked for changelog entries.
**What changed.** Three Pitfalls lines: open a hotfix PR once targeted tests are green; build the post-promote list from merged tickets and mem0 and run owed backfills as numbered steps; check every PR wrote its changelog entry before promote.

## 2026-10-22 — production is main at a SHA, never "on" a tag

> reflect · 2026-10-22 · 889d1f76 · correction · applied · seen 1

**What happened.** A report said production "stays on prod/…". Andres read it as a branch: "why is prod on that branch should it not just be on main, what is happening here."
**Why.** Under Model B production is a tagged commit of `main`; naming the tag alone sounds like a second long-lived branch.
**What changed.** Pitfalls line: describe production as `main` at a SHA with its tag, and say when this merge reaches it.
