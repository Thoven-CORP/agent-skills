# Archived skills

Retired Thoven-custom skills. **History, not an install source.**

`npx skills` discovers every file named `SKILL.md` under this repo (it walks `archive/` too). Each archived skill therefore keeps its body as `SKILL.md.archived`. That is the whole block: `add --skill '*'`, `add -s brainstorm`, and `update` cannot see these.

| Archived | Live path |
|---|---|
| `brainstorm` | `/grill-with-docs` then `/architect` |
| `investigate` (generic) | `/investigate-thoven` or `/diagnosing-bugs` |
| `dev` (GSD conductor) | retired. Slices are `/to-tickets`. `app/dev/` proto routes are unrelated |
| `session-memory` | `/workspace` Session Index |
| `meta` | retired 2026-12-13 (THV-2596): `/workspace` reads the Project live through the Linear MCP |
| `future-improvements` | retired 2026-11-23: a found problem outside the outcome is a Noticed line (law, "Stay on the outcome") |
| `workspace/references/remote-install.md` | retired 2026-12-15: `skills/dev/workspace/references/development-environment.json` lists what a new Mac installs |

`learnings/` holds the incident logs the skills carried until 2026-12-21, one file per skill, for history only. Nothing reads or adds to them: a lesson ends as a cut, a code fix, a check or a changed sentence (`thoven-reflect`).

Do not move these folders back under `skills/dev/`. Do not rename `SKILL.md.archived` to `SKILL.md`. A merge from an old branch that restores a retired live `SKILL.md` will make `npx skills add --skill '*'` install it again for everyone.

`scripts/assert-retired-skills-not-installable.sh` fails the commit if that happens.

`npx skills update` only refreshes skills already in `~/.agents/.skill-lock.json` whose `skillPath` still exists on GitHub `main`. After these left `skills/dev/`, update cannot revive them. Remove leftover lock rows with `npx skills remove brainstorm investigate dev`.
