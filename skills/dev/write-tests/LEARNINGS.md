# Learnings — write-tests (was test-audit)

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-03 — A privacy class test covers every write path to its audience

> reflect · 2026-12-03 · 34b5a095 · broken-rule · applied · seen 1

**What happened.** At 00:47 review found teacher-facing writes naming the kid: `JointLessons.names_sentence` unmasked in a booking service, two jobs and a controller. `teacher_mail_kid_names_spec.rb` globs only mailers and views, so it stayed green.
**Why.** The class test was drawn around the first leak it was written for, not around every path that reaches a teacher.
**What changed.** A Pitfalls line: a privacy class test covers every write path that reaches its audience (jobs, services, controllers, serializers, mailers, views).

## 2026-11-30 — A status, header or redirect promise is tested against a built server

> reflect · 2026-11-30 · THV-2255 · skill-gap · applied · seen 1

**What happened.** Search Console flagged a Soft 404 on 2026-11-29 (THV-2255): a missing teacher or unknown lesson slug returned 200. `app/lessons/[instrument]/page.test.tsx` (2d02995c8, THV-1481) asserted that `generateMetadata(...)` returned `{}` and that render throws, and passed while production streamed a 200 marked index, follow. The fix (9adc2342c) moved `notFound()` into `generateMetadata`, proved by `curl -I`.
**Why.** A streamed Next page sends its status before the body throws, so a render-level throw can never fail on the status. Step 2 named no seam for HTTP promises.
**What changed.** Pitfall: a promise about an HTTP status, header or redirect is tested against a built server's response (`next build && next start`, `curl -I`).

## 2026-11-30 — Red, then green held

> reflect · 2026-11-30 · 1c87b338 · success · applied · seen 1

**What happened.** Builders under 1c87b338 proved each fix red on base and green at the fix with no rework: agent-athv-2228-builder, "fails at `d0c774f3f` and passes at `431cac74d`", and agent-abuild-2242 (also agent-afix-2242).
**Why.** Step 3 asks for the red run and the green run of the same command, and the builders reported both.
**What changed.** Nothing; keep step 3 as written.

## 2026-11-23 — an audit deletes the dead code it finds

> reflect · 2026-11-23 · e2ee8938 · broken-rule · applied · seen 1

**What happened.** On 2026-11-23 Andres ruled "Own what you find" (Spec S19, S31, S32): "things that are like fixes and things that are found during review need to be either added as a sub-issue and worked on or just fixed". A sweep found about twenty skill lines that still taught filing instead. Here: "Audits edit tests only" listed dead production code and test-only seams as named follow-ups; CAMPAIGN.md did the same for seams and unrelated product discrepancies.
**Why.** The 2026-10-01 rule kept audits out of production code, and its escape hatch was a follow-up list nobody worked.
**What changed.** Edit shape: dead production code whose only callers are tests, and test-only seams, are deleted in the batch that unlocks them (S32); any other production change waits for Andres's yes. Handoff reports deletions and questions instead of follow-ups. CAMPAIGN.md cutover and product-defect lines point at the same rule. This narrows the 2026-10-01 entry.

---

## 2026-10-01 — A test audit changes tests only

> reflect · 2026-10-01 · memory:feedback_test_audit_means_tests_only · correction · applied · seen 1

**What happened.** A test audit proposed deleting about 5,700 lines of unmounted components as "batch A". Andres: "I wanted tests audited not actual code audited."
**Why.** Dead production code found by an audit is a separate decision with its own risk.
**What changed.** Already performed by "Edit shape" ("Audits edit tests only", with dead production code listed as named follow-ups). No Pitfall line.

## 2026-08-28 — Playwright design gates run on a production build, thin

> reflect · 2026-08-28 · memory:feedback_playwright_prod_build_thin_e2e · correction · applied · seen 1

**What happened.** On the Schedule build Andres said: "make sure for our tests that Playwright is against production and what is live, not dev — we have had scenarios that run green because it is ran against dev … when needed avoid heavy Playwright e2e; run mocked-fetch DOM tests and curl-the-stylesheet." Seven design specs had been green for weeks against `/dev/*` routes while `/teacher` was broken.
**Why.** A dev-only route proves the harness, not the product, and a long-running dev server serves stale CSS, so a DOM assertion passes over a missing stylesheet.
**What changed.** Pitfall line: Playwright design gates run on the production route of a production build and are labelled prod-build proof; e2e covers only what jsdom cannot (no-scroll locks, geometry, real clicks), everything else is vitest with mocked fetch on the real component; a curl of the served stylesheet asserts the class or custom property exists.

## 2026-08-14 — An unconsumed mockRejectedValueOnce fails the next test

> reflect · 2026-08-14 · memory:feedback_unconsumed_mock_once_cascades · tooling · applied · seen 1

**What happened.** In the invite page test a test queued `mockRejectedValueOnce`, then failed before the call it armed. The next test's first call rejected, and its assertion failed for an unrelated-looking reason. It looked like two bugs, or flakiness.
**Why.** `vi.clearAllMocks()` in `beforeEach` resets `mock.calls`, not queued one-time implementations, and a surviving `...Once` value beats the default the `beforeEach` sets.
**What changed.** Pitfall line: fix the earliest failure first and recount; run the file alone before calling it pollution (this one failed standalone); `vi.resetAllMocks()` drains the queue. Fixing the first failure fixed both, 8 of 8.
