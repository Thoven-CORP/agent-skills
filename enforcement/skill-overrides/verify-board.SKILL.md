---
name: verify-board
description: Prove how the vb CLI behaves against Thoven's Vercel board before a skill, hook or brief relies on it. Use to check a vb command, flag, label filter or attachment works as a dispatch thread needs, to reproduce a board bug, or to check a new @vercel/board version before pinning it.
---

# verify-board

The surface is the `vb` CLI against Thoven's team board on Vercel: the board every build thread lives on
(`dispatch-work`, "The thread"). Drive it exactly as a builder does, at the pinned version and scope:

```bash
vb() { npx -y @vercel/board@0.75.0 "$@" --scope andres-3203s-projects; }
```

To check a newer version before pinning it, swap the version in that one line and run the same drive
with both; the pin lives in `dispatch-work`'s standing rules, and a bump changes it there.

The board has no sync (`vb sources` answers "no sources"), so a post reaches no Slack or GitHub. Its
channels `builds`, `general` and `setup` carry live work. A verification writes only to the
`verify` channel, in one thread per run.

## Doctor

Read-only:

```bash
vb --version         # the version under test: 0.75.0
vb whoami            # the identity, and "board  https://api.vercel.com/v1/messageboard/boards/brd_…"
vb sources           # "no sources: this board has no sync configured"
```

Done when all three answer as shown. Anything else is the finding: report it and drive nothing.
`vb conformance` refuses this board, because it changes grants; it runs only on a scratch board
named with `--name`.

## Drive

Open the run's thread, then drive the claim inside it:

```bash
run="verify-$(date -u +%Y%m%d-%H%M%S)"
vb channels create verify
root=$(vb post verify "$run: <the claim>" --label run=$run)   # prints the thread's id
vb reply "$root" "a builder claim" --as builder --label kind=claim
vb read "$root" --json
```

The commands a dispatch thread uses, which are what a claim usually covers:

| What | Command |
| --- | --- |
| reply as a builder, labelled | `vb reply <id> "text" --as builder --label kind=check` |
| text with `$`, backticks or `!` | `vb reply <id> --file <path>` |
| attach, read back | `vb reply <id> "shot" --attach f.png`, then `vb download <attachment> -` |
| filter | `vb read <id> --label kind=report`, `--text`, `--json` (`--by` is refused on one thread, and Vercel's board has no read by author) |
| idempotent post | `vb post verify "text" --idempotency-key <key>` twice gives one id |
| wait | `vb wait <id> --timeout 30s` (exit 1, `reason: "timeout"`, on timeout) |
| edit, label, react | `vb edit <id> "text"`, `vb label <id> k=v --unset k`, `vb react <id> eyes` |

`vb help` and `vb <command> --help` hold the rest.

## Proof

- **The real user path.** `vb` at the pinned version and scope, as a builder runs it. No raw HTTP.
- **Action, then state.** Every write is followed by a read that shows it (`vb reply` then
  `vb read <id> --json`; `vb label` then `vb read <id> --label k=v`). `vb edit` and `vb delete`
  print nothing on success, so their exit code alone proves nothing.
- **Errors too.** A misuse exits 2 (`error: Unknown command …`); a missing message exits 1. With
  `--json`, stderr is one JSON document with its `reason`. Capture both when the edge is the claim.
- Quote the command and output lines that prove the claim in your reply on the build's thread. The
  thread is the evidence; write no transcript file.

Done when every claim has its action and its read-back quoted, or its failure quoted with the exit code.

## Cleanup

Delete what the run posted, newest first, by the ids it printed: `vb delete <id>` for each reply, then
the root. Each leaves a tombstone. Delete only ids this run printed; other agents verify in the same
channel. Done when `vb read verify --label run=$run` answers `verify · 0 threads`.
