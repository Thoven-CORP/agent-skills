# Learnings — journey-map

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-03 — The prospective family walks on a cheap phone over a slow connection

> reflect · 2026-12-03 · 34b5a095 · skill-gap · applied · seen 1

**What happened.** The Create account popup's art drew 37.3 s after the tap on Andres's phone, after a desktop production walk passed it.
**Why.** The roster gave the prospective family a 390 viewport and nothing else: no network, CPU or in-app browser conditions.
**What changed.** roster.md has a "Cheap-phone profile" section (390×844, Slow 3G, 4x CPU, Instagram's in-app user agent, sent over CDP), and the prospective family's device names it. qa-product's walk.md applies it.

## 2026-11-30 — Expected screens come from the spec, the frames and main, not the branch

> reflect · 2026-11-30 · 1c87b338 · skill-gap · applied · seen 1

**What happened.** On 2026-11-28 the seat map was built "read from the code on the branch", and the recorded walk passed the Passport: "The parent finished the Passport and landed on the family home." On 11-29 Andres wrote: "regression on the passport creation animation… losing the first journey stamp unwrap… moved immediately to the dashboard." Sign-up closed the step on Create, so the print, the first stamp and the showcase never ran, and no ruling cut them.
**Why.** Step 2 said "Read expected values from the code at the SHA", so the branch under test was its own answer key. CONFLICT fires only when code and spec disagree, and the spec never listed those moments.
**What changed.** Step 2 and Inputs: expected screens come from the spec, the frames and the journey as `origin/main` runs it; the code at the SHA supplies only exact strings; a step `main` shows that the branch skips is a finding.

## 2026-11-30 — Every way into a flow gets its own journey

> reflect · 2026-11-30 · THV-2148 · skill-gap · applied · seen 1

**What happened.** On 2026-11-25 a real parent clicked Schedule Free Intro on a teacher's profile while signed out, and the passport flow opened over the profile (THV-2148). Mixpanel showed rage clicks, dead clicks and two reloads; nothing reached Sentry or Render. The passport was built "from any of the three starts" (THV-1701), and checking the other ways in went to manual QA.
**Why.** Step 2 asks for one entry per journey, so nothing asked for every way in, or for an intent that starts signed out and has to survive sign-up.
**What changed.** Pitfall: list every way into a flow (public-page buttons signed out, dashboard, email or gift link), walk each to its end, and check that only one flow is on screen at a time.

## 2026-11-30 — Seeds carry the longest real content, not only real-length names

> reflect · 2026-11-30 · THV-2224 · skill-gap · applied · seen 1

**What happened.** A long session note broke out of its card in Private Lessons → Sessions (THV-2224, screenshot 2026-11-29). A dogfooder found it, not a QA run.
**Why.** Step 3 asks for names of real length and for past sessions and notes, but not for the longest real body a surface shows.
**What changed.** Pitfall: seed each persona with the longest real body for every text field its journeys show, with the maximum length read from production.

## 2026-11-28 — Persona and journey creator from a roster; the inert-test scan leaves

> session · 2026-11-28 · THV-2197 · correction · applied · seen 1

**What happened.** THV-2193 grill: journey-map is "a product flow QA creator skill ... it doesn't understand the context of our user base ... adult learners, teachers, parents, older teachers, younger teachers, a platform that's built for under 13 ... teens ... simulate real usage, try to simulate production cases".
**Why.** Seats came only from the spec, so a persona the spec never named went unwalked, and seeds were not production-shaped. The inert-test scan was a check in a skill; checks live in code (the frontend's `vitest/no-disabled-tests` and `no-conditional-in-test` rules already cover skips).
**What changed.** references/roster.md holds the personas and their staging seeds; the skill picks personas the change reaches, writes goal journeys with observables, and a seed line per persona. Deleted scripts/inert-tests.mjs and its test.

## 2026-11-23 — A QA run walks every seat the spec names, and a journey that cannot fail is not coverage

> reflect · 2026-11-23 · e2ee8938 · skill-gap · applied · seen 1

**What happened.** THV-2003: on Nov 20 the first adult to sign up as "Myself" after the Music Passport launch (Nov 16) got the kid onboarding. The server refused every answer and no date of birth was saved. Mixpanel and Neon showed it, not QA. qa-flow first ran on the Passport on Nov 21, after the fix. The adult e2e journey (`e2e/parent-p2/journeys/j1-adult-myself.spec.ts`, Sept 5) held its face check at line 76 in `.catch(() => {})` until f5a53331c removed it on Nov 22.
**Why.** qa-flow picked its own paths, and no step read the spec's seats. The spec named the adult (story 44, DD9, F14), and nothing turned that row into a walk. Nothing checked whether an existing journey could fail.
**What changed.** New skill (Spec S34): it writes one storyline per seat from the spec, the Log and the code at the SHA. `scripts/inert-tests.mjs` lists swallowed assertions, skips and files with no `expect`, and `scripts/inert-tests.test.mjs` covers it, the empty-input refusal included. qa-flow Step 1 runs it first. First run on the Music Passport spec: the adult seat's storyline, a `CONFLICT` between story 44's "no list" and the 2026-11-20 ruling the code follows, and eight skipped or `fixme` passport tests.
