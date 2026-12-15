# Walk a change as its users

For a branch, a local build or staging. The walk runs on the mini (`run-on-mini`, "browser work"). Load agent-browser's guide first: `agent-browser skills get core`.

## Before the first journey

- **Read the product at the SHA under test**, never a working tree other sessions write to: `git -C ~/thoven/frontend worktree add --detach <dir> <sha>`. Find the hard gates that set the order (a control `disabled` until an earlier step is done, a `*-gates.ts` module), and the routes that exist but sit off the live path. Done when you know each journey's entry route and which journey must run first.
- **Log in.** On staging, take the persona's credentials from `~/thoven/.secrets/staging.env` (the `STAGING_QA_*`, `STAGING_KERI_*` and `STAGING_SWEEP_TEEN*` households) and inject the API login's token; never print a value. When the change touches sign-in, redirects, role routing or an onboarding gate, that path is a journey, so walk it through the UI. Students sign in with username and passcode on their own auth (`student_token`), so a parent and a student session sit side by side.

## Each journey

1. Clear the evidence and start the recording, both scratch in a task-named directory:

   ```bash
   agent-browser network requests --clear; agent-browser console --clear; agent-browser errors --clear
   agent-browser network har start <run>/<journey>.har
   agent-browser record start <run>/<journey>.webm <entry-url>
   ```

2. **Act as the persona.** Set the viewport to its device (390 wide for a parent or teen on a phone, 1280×720 for a teacher at a desk). A phone persona's landing, conversion or dashboard journey, and any journey through a change that adds images, animation or pixels, runs on `journey-map`'s cheap-phone profile (roster.md) and records the numbers in Network and performance below. Act only on what the screen shows: the code you read before the first journey sets the journey order, never the persona's moves, because a walker who knows the code acts like a perfect user and misses what a literal one hits. Move at human speed (`agent-browser type`, a second between actions) so the video plays at 1x. Weave in what people do: go back, refresh, cancel and reopen, switch child, leave a form half-filled and return.
3. **Ask what else this user would do here**, and do it when the door is two-way: change a date, open the other child, try the action twice.
4. **Post each finding the moment it repeats** as one reply in the build's thread (main's own notes when main walks): journey, step, route, what you saw, what the persona expected, the recording timestamp, and one `agent-browser screenshot --annotate` capture attached. Retry once first; a finding that does not repeat is a note, not a finding. Then keep walking.
5. Stop and save: `agent-browser record stop`, `agent-browser network har stop`. Read `network requests --status 400-599`, `network requests --method POST` (one per user intent), `console` and `errors`. Each unexplained 4xx, 5xx, duplicate POST or console error is a finding.

Done when the persona reached the journey's end state, or a one-way door, and the recording and HAR are stopped. The recording rides on the report; delete the local files after.

## Off-screen effects

Where the journey implies an effect the screen cannot show (an email, an SMS, a Stripe object, a job, a credit moved), confirm it once at the end: a read-only query on staging's database or the provider's test dashboard, quoted with its id or count. Staging has no Mixpanel token and sends no analytics, so an analytics event is proven by a unit test on its track call and, after publish, by production Live View.

## Network and performance

Every journey on the cheap-phone profile quotes four numbers in its reply, read from the HAR and the page: tap-to-usable (the tap to the first control that answers), tap-to-art-drawn (the tap to the surface's last image decoded), bytes transferred, and cumulative layout shift from a `layout-shift` `PerformanceObserver`, with shifts flagged `hadRecentInput` reported beside the total. A number over a budget in `scripts/perf/budget.json` is a finding.
