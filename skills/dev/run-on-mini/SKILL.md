---
name: run-on-mini
description: Runs a test, build, browser check or bin/verify on the Mac mini against the laptop's saved changes, waits on the run, and frees mini disk. Use when the Bash guard routes heavy work to the mini.
---

# Run on mini

Heavy work (bin/verify, builds, e2e, whole suites, browser captures) runs on the mini, the host whose `~/.config/thoven/host.json` says `mini`. The laptop's Bash guard refuses it locally and names this skill. Product code is never edited on the mini through this skill: coding there uses its own worktree and the normal branch and PR.

## Pitfalls

- Read mini-side logs and screenshots yourself over the ssh host in `~/.config/thoven/host.json`. (LEARNINGS 2026-10-31)
- "could not read Username for 'https://github.com'" on the mini means a clone's origin is https with an expired `gh` token. Fix it with ssh remotes: `ssh <host> git -C ~/thoven/<repo> remote set-url origin git@github.com:Thoven-CORP/<repo>-remote.git`. `remote-verify` checks the fetch first and exits 5 with that fix. If `gh` itself is needed there, `! ssh -t <host> gh auth login -h github.com`, and put the one-time code and `https://github.com/login/device` in the reply. (2026-11-17)
- On the 8 GB mini, run one check or browser at a time, and free space first when `df -h /` is under 15 GiB.

## Pick the route

| What runs | Route |
|---|---|
| `bin/verify` | `remote-verify`, below |
| Any other test, build or browser check of saved changes | [references/mirror-run.md](references/mirror-run.md) |
| A page-speed or layout-shift measurement (frontend `pnpm run perf:popup`, `pnpm run perf:cls`) | [references/mirror-run.md](references/mirror-run.md), as a browser check |
| Mini disk under 15 GiB, or asked to free space | [references/free-space.md](references/free-space.md) |

## remote-verify

`remote-verify` is the full verify: it runs when an integration branch lands in `main` or Andres asks (check-build `references/branch-lands.md`). A ticket branch runs `check-build`'s `thoven-check` instead, on the laptop, and its whole suite runs nowhere. From inside the laptop's frontend or backend checkout: `~/thoven/agent-skills/enforcement/bin/remote-verify --base <integration branch>`. It ships HEAD, the uncommitted patch and untracked files (never secrets, `node_modules` or build output) to a throwaway worktree on the mini and runs `bin/verify` there. HEAD must be on an origin branch. `--help` lists the flags and exit codes. Paste its `THOVEN_VERIFY` block verbatim, `THOVEN_VERIFY_BEGIN` through `THOVEN_VERIFY_END`; `concurrency: 1` in it means the mini was busy. When the mini is unreachable, report verify blocked.

**Done when:** the block is in your report, with each FAIL row fixed or raised by name.

## Run a command on the mini

`~/thoven/agent-skills/enforcement/bin/mini-run -- <command>` runs one command from the mini's home and exits with that command's exit code. Output comes back on stdout and the route on stderr. It goes over Rex when `host.json` names a `rexHost` that answers, and over ssh to `heavyHost` otherwise. `rexHost` is the label `rex hosts` prints, never the ssh alias. Start a run you may need to end early with `--label <name>`, and end it with `mini-run --stop <name>`, which kills only that run's process tree. `--help` has the rest.

**Done when:** the exit code and the `route=` line are in your `kind=check` reply (in a build) or your reply.

## Wait for a mini run

A mini run outlasts one foreground call, and a bare `sleep N` is blocked. Start it in the background writing a laptop log that ends in a marker, then wait on the marker with one Monitor loop whose `timeout_ms` is the run's budget:

```bash
log=<scratch dir>/<run>.log
{ remote-verify --base <branch>; echo "RUN_END exit=$?"; } > "$log" 2>&1   # background
until grep -q '^RUN_END' "$log"; do sleep 5; done; tail -n 40 "$log"     # Monitor
```

Wrap a `mini-run -- thoven/bin/remote-check …` call the same way. macOS has no `timeout`, so `timeout_ms` is the bound.

**Done when:** `RUN_END` is in the log and you have read its exit code and the run's last lines.

## Report

The exact command, the host, the source paths, branches, HEADs and dirty-input identity, the exit code and its result line, as a `kind=check` thread reply with any cited capture attached; delete the local log. A green mini run proves that captured input passed that command, not a causal fix (that is `prove-claim`), hosted CI or production behaviour.

**Done when:** the report carries every field above, and a failed run says which field failed.