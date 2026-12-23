# Run a check through the test mirrors

Use `remote-verify --feedback --base <comparison ref>` at a clean commit, even before pushing. For a command against saved, uncommitted files, use a named one-way Mutagen pair. The mini runs on an isolated copy of those files and withholds output until it checks both mirrors again.

## 1. Pick the input and the command

Resolve the frontend and backend pair the task names, never whichever tree is current, and record each path, branch, HEAD and saved dirty files (unsaved editor buffers do not travel). Choose the smallest command that tests the claim from the checkout's `TESTING.md`, and say whether it needs a real backend, browser, database or provider.

**Done when:** the pair and the command are written down.

## 2. Pick the transport

An already pushed commit and a single command: `mini-run --tree <repo> <sha> -- sh -c 'pnpm install --frozen-lockfile && <command>'` makes the worktree, runs and removes it. Several commands, or a server they share, need a tree of your own, the shape `remote-verify` uses: `mini-run -- git -C ~/thoven/<repo> fetch -q origin <sha>`, then `git -C ~/thoven/<repo> worktree add --detach ~/thoven/runs/<label> <sha>`, install its dependencies, run the command there with `mini-run`, and `git worktree remove` it when the run ends. A tree that must outlive the run gets `git worktree lock --reason "<ticket and why>" <path>`, which `thoven-gc` respects. Skip step 3.

Saved edits outside a commit take the mirror route. `thoven-check` evidence requires a clean committed snapshot and resolved comparison base; a VCS-free mirror capture alone is not that evidence. If it cannot represent the requested commit and base, report the proof unavailable rather than crediting a mirror result as `thoven-check`. `mutagen sync list` shows a session per selected checkout, targeting a mirror under `~/thoven/mirrors*/` or `~/thoven-test-mirrors/` and never a coding tree, primary clone or home itself. A missing session for unpushed edits is a setup gap: creating one needs Andres's setup go-ahead. A new session ignores VCS metadata, `.env` and secret paths, keys, `node_modules`, caches, build output, logs and local DB volumes, and keeps source, migrations, fixtures and lockfiles ([Mutagen ignores](https://mutagen.io/documentation/synchronization/ignores/)). Never sync a credential to make a test pass.

**Done when:** the worktree sits at the pushed SHA and the run's exit code is in hand, or each session targets its mirror and shows no errors or conflicts.

## 3. Capture and run through the mirrors

Run `mini-run --mirror <frontend-session> <backend-session> --in frontend|backend -- <command>`. Check both laptop paths against the intended checkouts. Both sessions must target the profile’s SSH host and a single VCS-free mirror root with sibling `frontend` and `backend` directories. The runner checks their names, endpoints, direction and health, flushes the pair and transfers this checkout’s `remote-check` to a temporary location. It binds the pair variables to the isolated copies and prepares dependencies there. A backend Rails command gets a private local test database.

After the command, the same pair must flush again. Only a stable capture with intact output publishes the command's original result. A failed command stays failed. Record the run directory and verdict from stderr. A mirror command proves only the observed behavior on the saved copies. Use committed feedback for reuse.

For a browser check, the browser runs headless on the mini with a test profile. A laptop Chrome or Computer Use connector controls the laptop, not the mini. Before the browser launches, curl the target and stop on anything but 200: an expired preview token serves a sign-in wall that reads as a slow page. Mint a fresh preview token for each run, give each page load a timeout, and close the browser in a `finally`.

**Done when:** the run folder, exit code and `--verify` verdict are in hand, and every service the run started is stopped.
