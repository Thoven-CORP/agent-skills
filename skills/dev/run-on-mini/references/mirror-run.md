# Run a check through the test mirrors

A pushed commit runs in a throwaway mini worktree at its SHA. Unpushed edits travel instead: each laptop checkout syncs to a disposable mini mirror (`~/thoven/mirrors/<repo>`) through a named Mutagen session, laptop to mini, `one-way-replica`. The mini-side `thoven/bin/remote-check` runs a command against a frozen copy of the mirrors, never the mirrors themselves, and prints the run folder on its last line.

## 1. Pick the input and the command

Resolve the frontend and backend pair the task names, never whichever tree is current, and record each path, branch, HEAD and saved dirty files (unsaved editor buffers do not travel). Choose the smallest command that tests the claim from the checkout's `TESTING.md`, and say whether it needs a real backend, browser, database or provider.

**Done when:** the pair and the command are written down.

## 2. Pick the transport

A pushed commit (push a committed input first) runs in a throwaway worktree, the shape `remote-verify` uses: `mini-run -- git -C ~/thoven/<repo> fetch -q origin <sha>`, then `git -C ~/thoven/<repo> worktree add --detach ~/thoven/runs/<label> <sha>`, install its dependencies, run the command there with `mini-run`, and `git worktree remove` it when the run ends. Skip step 3.

Only unpushed edits take the mirror route. `mutagen sync list` shows a session per selected checkout, targeting a mirror under `~/thoven/mirrors*/` or `~/thoven-test-mirrors/` and never a coding tree, primary clone or home itself. A missing session for unpushed edits is a setup gap: creating one needs Andres's setup go-ahead. A new session ignores VCS metadata, `.env` and secret paths, keys, `node_modules`, caches, build output, logs and local DB volumes, and keeps source, migrations, fixtures and lockfiles ([Mutagen ignores](https://mutagen.io/documentation/synchronization/ignores/)). Never sync a credential to make a test pass.

**Done when:** the worktree sits at the pushed SHA and the run's exit code is in hand, or each session targets its mirror and shows no errors or conflicts.

## 3. Capture and run through the mirrors

```bash
mutagen sync flush <session>...
~/thoven/agent-skills/enforcement/bin/mirror-git <session>...
mini-run -- thoven/bin/remote-check --label <name> --in frontend|backend --meta branch=<b> --meta head=<sha> -- <command>
mutagen sync flush <session>...
mini-run -- thoven/bin/remote-check --verify <run dir>
```

Run it in the background and wait as SKILL.md, "Wait for a mini run", says. `--verify` prints STABLE when no laptop edit arrived mid-capture; CHANGED (exit 90) means rerun on a stable capture. Exit 91 is a missing mirror, 92 a failed dependency install. The run uses an isolated test database and unique ports, never production data.

`mirror-git` gives each mirror the checkout's HEAD, branch and `origin/main`, because the sessions ignore `.git` and a check that asks git otherwise fails on the mini alone. It exits 1 and names the tracked files that differ when a mirror is behind: flush and run it again.

A backend spec run takes CI's environment and no `.env`, the values `.github/workflows/ci.yml` sets:

```bash
env RAILS_ENV=test DATABASE_URL=postgresql://localhost/postgres TEST_DATABASE_URL=postgresql://localhost/neondb_test_<label> DEVISE_JWT_SECRET_KEY=test-secret-key-for-ci-environment REDIS_URL=redis://localhost:6379/0 <command>
```

The mini's dev `.env` points mail links at its local stack and sets the boot variables, so specs that pass in CI fail under it (2026-12-02: 14 examples).

For a browser check, the browser runs headless on the mini with a test profile. A laptop Chrome or Computer Use connector controls the laptop, not the mini. Before the browser launches, curl the target and stop on anything but 200: an expired preview token serves a sign-in wall that reads as a slow page. Mint a fresh preview token for each run, give each page load a timeout, and close the browser in a `finally`.

**Done when:** the run folder, exit code and `--verify` verdict are in hand, and every service the run started is stopped.