# Thoven agent skills

Private repo of **Thoven-custom** agent skills. Install once globally; they then work in Cursor, Claude Code, and Codex in every repo — frontend, backend, and everything else.

This is the source of truth. Skills no longer live inside `frontend` / `backend`.

## Who this is for

Anyone at Thoven who uses an AI coding agent on our repos. You need:

1. GitHub access to the `Thoven-CORP` org (this repo is private).
2. Node.js so `npx` works.
3. GitHub auth on your machine (`gh auth login` or SSH keys that can clone this repo).

For a new Mac or remote mini, the [sanitized inventory](skills/dev/workspace/references/development-environment.json)
lists Thoven development skills, third-party sources, project-local skills, agent helpers,
and user-scoped Claude plugins. Publish the reviewed revision first; updating Thoven alone does
not install the third-party catalog on a new machine.

## Install (once)

```bash
npx skills add Thoven-CORP/agent-skills -g -y \
  -a claude-code -a cursor \
  --skill '*'
```

That copies skills into the canonical `~/.agents/skills/` catalog and links them for Claude Code and Cursor. Codex discovers that canonical catalog directly; do **not** also target `-a codex`, which creates a second model-visible symlink catalog and can exhaust Codex's skills-context budget.

Restart the agent (new Cursor chat / new `claude` session) so it picks them up.

⚠ **Keep the `-a` flags. Do not run the bare `npx skills add … -g -y`.**

Without them the installer auto-detects every agent it can find, including **PromptScript**, which
does not support global installs at all. It then fails **once per skill** and prints a wall of red:

```
Failed to install 99
  ✗ debug               → PromptScript: PromptScript does not support global skill installation
  ✗ publish             → PromptScript: PromptScript does not support global skill installation
  … ×99
```

**That output is a lie about what happened.** Hit 2026-08-17: all four real targets installed
fine and only the PromptScript link step failed. Nothing is left half-installed. Verify rather
than re-running blind — check any skill you just changed actually landed:

```bash
grep -l "<a line you just added>" ~/.agents/skills/*/SKILL.md \
  ~/.claude/skills/*/SKILL.md ~/.cursor/skills/*/SKILL.md \
  ~/.hermes/skills/*/SKILL.md
```

The canonical hit is what matters for Codex; agent-specific hits confirm the other requested adapters.

## Install as Claude Code plugins, by department (optional)

This repo is also a Claude Code plugin marketplace, `thoven-skills`. Each plugin is one small department of work, so you install only the ones you use. It is an alternative to the `npx skills add` route above, which is unchanged and still installs every skill. Use one route per machine so a skill is not installed twice.

| Plugin | Skills | For |
| --- | --- | --- |
| `thoven-design` | 8 | Paper designer, art, branding and copy, cutting AI tells, design research, interface craft, design QA, teardowns |
| `thoven-product` | 4 | Product fundamentals, product map, user journeys, legal-risk triage |
| `thoven-research` | 4 | Cited research, multi-agent research, market and investor research, text-thread analysis |
| `thoven-learning` | 3 | Learning science, Socratic tutor, courses |
| `emil` | 20 | Third party (Emil Kowalski): animation, gestures, prototyping, design review |
| `interfaces` | 16 | Third party (Jakub Krehel): typography, colour, layout, accessibility, explain-interface, variants |

```
/plugin marketplace add Thoven-CORP/agent-skills
/plugin install thoven-design@thoven-skills
/plugin marketplace update thoven-skills
```

A cloud session (claude.ai/code, project chats and threads) does not keep a `/plugin install`; it loads the plugins on the claude.ai account (Anthropic: *Install and manage plugins*, Cloud session tab). Ours are zips in the Organization library, built by `scripts/build-cloud-plugin.py`: one zip per department plus `thoven-workflow`, every other skill in `enforcement/config/skills-invocable.txt`, with third-party skills fetched from upstream and the enforcement overrides applied. After a skill or the invocable list changes, run it and re-upload the zips it prints at claude.ai Organization settings, Plugins. A plugin's skills run as `/<plugin>:<skill>`, for example `/thoven-design:thoven-branding`.

**Third-party plugins** (`emil`, `interfaces`) are not copied into this repo. The marketplace points at the author's GitHub repo, so `/plugin marketplace update thoven-skills` pulls the author's latest. Updating your local `npx` or vendored copies does not change them. To pin one, add a `sha` to its source in `plugins/departments.json` (`upstream`).

**Where the list lives.** `plugins/departments.json` is the only list of which skill sits in which department, and of the upstream plugins. After you edit it, run `scripts/build-plugins.py`: it writes each `plugins/<dept>/.claude-plugin/plugin.json`, symlinks the skills into `plugins/<dept>/skills/` and rewrites `.claude-plugin/marketplace.json`. `scripts/build-plugins.py --check` fails when those files are stale. A skill sits in one department only. The plugins carry no version, so every push to `main` reaches installed users on their next `/plugin marketplace update`. The departments are for non-coding work; engineering skills reach engineers through each repo's vendored `.claude/skills/`. Skills tied to one person's machine (Obsidian vault, Mac mini, the dispatch and worktree harness) stay out of every department; the `npx` route still installs them.

## Update after we change skills

Two commands update two sets of skills, then two follow-ups put your local setup back. Run them in
this order.

**1. Thoven skills (this repo).** Re-run the install command, **with the `-a` flags**. It overwrites
the global copies with whatever is on `main`.

```bash
npx skills@latest add Thoven-CORP/agent-skills -g -y -a claude-code -a cursor --skill '*'
```

**Push first.** The installer reads `main` on GitHub, not your local checkout, so an unpushed
commit installs nothing and reports success.

**2. Third-party skills** (cursor/plugins, Matt Pocock, Sentry, Vercel and the rest). The command in
step 1 does not touch these.

```bash
npx skills@latest update -g
```

It updates only skills you already have and adds none. To rehearse it, run it with `HOME=<scratch dir>` and your real Node's `bin` first on `PATH`: a `mise` shim under a fake `HOME` has no Node and waits for ever. To add a new third-party package, use
`npx skills@latest add <owner>/<repo> -g -y -a claude-code -a cursor`, then continue with steps 3 and 4.
A machine set up before 2026-10-28 lacks the tstack PR skills and the Krehel and Emil design skills that
orchestrate and dispatch-work now route to. `pr-wait` needs `gh` and `python3`.

```bash
npx skills@latest add t3dotgg/tstack -g -y -a claude-code -a cursor
npx skills@latest add jakubkrehel/skills -g -y -a claude-code -a cursor \
  --skill build-design --skill state-machine
npx skills@latest add emilkowalski/skills -g -y -a claude-code -a cursor --skill break-ui
```

`teardown` is our own copy in `skills/dev/teardown` (MIT, from `jakubkrehel/skills` at its 2026-11-12 removal; upstream deleted it, so it gets no updates). It installs with step 1.

**3. Put the local patches back.** Both commands overwrite the skill folders, which reverts our
fixes (the `deslop` description, skill names, the model-invocation
allowlist). This restores them. It also runs at the start of every new session, so a fresh `claude`
session does the same, and it prints nothing unless it changed something.

```bash
python3 ~/thoven/agent-skills/enforcement/hooks/reapply-skill-patches.py
```

Where the patches live is in [`enforcement/README.md`](./enforcement/README.md).

**4. Shrink the model-visible catalog** (below).

```bash
bash ~/thoven/agent-skills/scripts/apply-skill-visibility.sh
```

Then start a new `claude` or Cursor session.

**Installer settings and archived skills.** [`enforcement/config/skills-installer.yaml`](./enforcement/config/skills-installer.yaml)
makes every install global, links it to Claude Code and Cursor only, and lists the skills Andres archived, so no
install or update brings one back. On a new Mac, copy it to `~/.config/skills/config.yaml` before the first install.
Its comments say how to archive a skill or bring one back.

Do **not** run `npx skills remove --all` — that would also wipe third-party skills (GSAP, Neon, Matt Pocock, etc.).

### Keep the model-visible catalog small

After **any** `npx skills add` or update, run the script in step 4 above:

```bash
bash ~/thoven/agent-skills/scripts/apply-skill-visibility.sh
```

Every skill stays where `npx skills` installed it, so `npx skills update` and the Claude Code links keep working. The Pstack suite, `/qa-product`, daily Thoven workflows, retained Better/Interface/Transitions/Emil design skills, and the Matt Pocock skills used routinely stay visible to Codex. The script switches the rest off for Codex only, with a managed block of `[[skills.config]] enabled = false` entries in `~/.codex/config.toml`, so they cannot exhaust its skills-context budget. Entries outside the block's markers are left alone. A skill installed since the last sync stays on: the script adds it to `~/.agents/.codex-activated-skills` and names it in its output. Switch it off with `deactivate <name>` if Codex does not need it.

To use one of those skills in Codex, switch it on and start a new Codex session:

```bash
bash ~/thoven/agent-skills/scripts/apply-skill-visibility.sh activate sentry-ruby-sdk
```

`deactivate sentry-ruby-sdk` switches it off again. Claude Code and Cursor see every installed skill either way.

### Pstack composition

Pstack stays third-party and installs from its own source. Thoven skills compose with it rather than copying it here:

- `/poteto-mode` frames nontrivial work; `/how`, `/why`, `/teach`, and `/recall` supply a grounded mental model.
- `/qa-product` is Thoven's product-verification loop: it chooses realistic state, drives the real user path, and leaves criterion-level evidence.
- `/create-verification-skill` and `/maintain-verification-skill` create and keep a product-specific control surface and Feature Map. When one exists, `/qa-product` uses it rather than inventing one-off browser scripts.

## How to use them

In Claude Code / Cursor, invoke by name:

```
/qa-product
/publish
/check-build
```

Or ask in plain English ("run thorough QA before publish") — the skill descriptions are what the agent matches on.

### Nested skills (one name, two workflows)

These detect which repo you are in and load only that side:

| Skill | Backend (Rails / `Gemfile`) | Frontend (Next.js App Router) |
|---|---|---|
| `publish` | BE release | FE release |
| `orchestrate` | BE routing | FE routing |

If detection is ambiguous, the skill asks once.

`check-build` works the same way in either repo: run the targeted checks the diff selects, paste each command and its pass line, and fix what fails. The full `bin/verify` runs when Andres asks or once at the parent, before the integration PR into `main`.

### Renames (old → new)

| Old | New |
|---|---|
| `/manual-qa` | `/qa-product` |
| `/to-prd` | `/to-spec` |
| `/to-issues` | `/to-tickets` |
| `/brainstorm` | `/grill-with-docs` then `/architect` |
| `/investigate` (generic) | `/debug` |
| `/dev` (GSD conductor) | retired — `/to-tickets`. `app/dev/` proto routes stay |
| `codebase-memory` (`codebase-memory-mcp`) | `/graphify` + the `graphify` CLI (2026-08-21) |
| `dialkit` | `/interface-craft` — it absorbed dialkit whole (2026-09-03) |
| `future-improvements` | retired — law, "Stay on the outcome" (2026-11-23) |

`email-writing` is unchanged — that is outbound email in Andres's voice, not Rails mailers.

Retired bodies live in [`archive/`](./archive/README.md) as `SKILL.md.archived`. The installer only discovers a file named `SKILL.md`, so `npx skills add --skill '*'` and `npx skills update` cannot install or refresh them. Do not put a `SKILL.md` back under `skills/dev/brainstorm`, `skills/dev/investigate`, `skills/dev/dev`, `skills/dev/codebase-memory`, `skills/dev/dialkit`, or `skills/dev/future-improvements` — `scripts/assert-retired-skills-not-installable.sh` fails if a merge does that.

## Layout

```
skills/dev/    engineering + personal-dev workflows
skills/exec/   executive assistant, outreach, CFO, fundraising
archive/       retired skills — SKILL.md.archived only, never installable
```

Each skill is `skills/<bucket>/<name>/SKILL.md` plus optional `references/`, `scripts/`, `templates/`.

## What this repo is not

Do **not** copy third-party or plugin skills in here. Those stay where they already install from:

- `mattpocock/skills`, `Jeffallan/claude-skills`
- `neondatabase/agent-skills`, `greensock/gsap-skills`, `heygen-com/hyperframes`
- `cursor/plugins` (pstack, deslop, verification helpers and thermos)
- `emilkowalski/skills`, `jakubkrehel/skills`, `t3dotgg/tstack`, `janestreet/agent_skills`
- Claude Code plugins and their enabled state: see the [sanitized inventory](skills/dev/workspace/references/development-environment.json)

One exception: `skills/dev/teach-course` is our renamed fork of `mattpocock/skills`' `teach`, adapted for the desktop app. Installing the original would overwrite pstack's `teach`, which has the same name.

Frontend/backend still keep **lockfile** copies of Neon / GSAP where the product needs them. Do not `git rm` those.

## Adding or changing a skill

1. Edit or add the folder under `skills/dev/` or `skills/exec/`.
2. Frontmatter `name:` must match the folder name.
3. Commit the exact paths in `git worktree add --detach <tmp> origin/main` and `git push origin HEAD:main`, with no PR: this repo is internal and runs no CI. Everyone then re-runs the install command above.

Do not add skills by copying them into `frontend/.claude/skills` or `backend/.claude/skills` anymore.

## Help

- Routing (which skill when several match): `frontend/.claude/docs/SKILL_AND_AGENT_ROUTING.md` and `backend/.claude/docs/SKILL_AND_AGENT_ROUTING.md`
- What belongs in this repo: [AGENTS.md](./AGENTS.md)
