# Production, after a publish

A health walk on thoven.co once the release is live: each persona's core journeys plus the ones the release changed. The target is overall health and the friction each feature shows. It reads; the only writes are between the ghost accounts.

## Accounts

The ghost household in `~/thoven/.secrets/thoven-prod.env` (`GHOST_TEACHER_*`, `GHOST_PARENT_*`, `GHOST_STUDENT_*`): test accounts that publish's smoke also uses, so nothing locks, drains or spends them. Load the file in the shell that logs in and never print a value. Every other account on production is a real family.

## Steps

1. **Confirm the release is live** before the first journey: a route or response only the new build has. Done when one probe per repo proves the promoted SHA serves.
2. **Walk each persona's core journeys and the changed ones** as [walk.md](walk.md) says, with these limits: book, cancel and message only between ghost accounts; spend no real card; a journey that would touch a real family's row stops at that step and is reported.
3. **Walk the conversion surface** (sign-up, the Create account popup, the public pages) as the prospective family on the cheap-phone profile, recording [walk.md](walk.md)'s Network and performance numbers on thoven.co.
4. **Confirm money and booking state with a read-only query** on the laptop through Neon (project in `debug`'s `references/vendor-access.md`), quoting the row id: the browser can show "Booked!" with no row written.
5. Diagnose and report with [diagnose-and-report.md](diagnose-and-report.md), adding one line per feature walked: healthy, or the friction it showed.

Done when every persona has walked its core journeys and the changed ones, or stopped at a named step, and every feature walked has its line.
