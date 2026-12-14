#!/usr/bin/env bash
# Tests for check-banned-phrases.sh: refuses empty input, catches each phrase, passes clean text.
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
script="$here/check-banned-phrases.sh"
lab="$(mktemp -d)"
trap 'rm -rf "$lab"' EXIT
failures=0

check() {
  local label="$1"; shift
  if "$@"; then printf 'ok   %s\n' "$label"; else printf 'FAIL %s\n' "$label"; ((failures += 1)); fi
}

# Writes one line to a fresh skill file and prints the check's exit code for it.
code_for() {
  local dir="$lab/$1"
  mkdir -p "$dir"
  printf '%s' "$2" > "$dir/SKILL.md"
  bash "$script" "$dir" >/dev/null 2>&1 && echo 0 || echo $?
}

check "refuses an empty file" test "$(code_for empty '')" = 2
mkdir -p "$lab/nothing"
check "refuses a folder with no scannable file" test "$(bash "$script" "$lab/nothing" >/dev/null 2>&1 && echo 0 || echo $?)" = 2
check "refuses a missing path" test "$(bash "$script" "$lab/missing" >/dev/null 2>&1 && echo 0 || echo $?)" = 2
i=0
for phrase in 'The frame wins on what it shows.' 'Check the code matches the frame.' 'The Spec is a contract.' 'Read the Truth order.' 'Each state matches its Paper frame.' 'The quirk is named in Rulings.' 'Start at AGENTS_INDEX.md.' 'Read references/PROJECT_SNAPSHOT.md.' 'Read the Project snapshot first.' 'Hand off to session''-memory.' 'Plan with /writing''-plans.' 'Run implement''-spec.'; do
  i=$((i + 1))
  check "hits: $phrase" test "$(code_for "bad$i" "$phrase"$'\n')" = 1
done
mkdir -p "$lab/claude" && printf '"Andres ruled" with the date.\n' > "$lab/claude/CLAUDE.md"
check "hits attribution in a CLAUDE.md" test "$(bash "$script" "$lab/claude" >/dev/null 2>&1 && echo 0 || echo $?)" = 1
mkdir -p "$lab/dsn/design/art" && printf '"Andres ruled" with the date.\n' > "$lab/dsn/design/art/x.md"
check "hits attribution in design/x.md" test "$(bash "$script" "$lab/dsn" >/dev/null 2>&1 && echo 0 || echo $?)" = 1
mkdir -p "$lab/dmd" && printf '"Andres ruled" with the date.\n' > "$lab/dmd/DESIGN.md"
check "hits attribution in a DESIGN.md" test "$(bash "$script" "$lab/dmd" >/dev/null 2>&1 && echo 0 || echo $?)" = 1
mkdir -p "$lab/lrn" && printf '"Andres ruled" on 2026-11-23.\n' > "$lab/lrn/LEARNINGS.md"
check "passes attribution in a LEARNINGS.md" test "$(bash "$script" "$lab/lrn" >/dev/null 2>&1 && echo 0 || echo $?)" = 0
check "passes attribution quoted in a LEARNINGS file" test "$(code_for hist '"Andres ruled" on 2026-11-23.'$'\n')" = 0
check "passes the new authority wording" test "$(code_for good1 $'Code on `main` outranks every doc; a frame older than the code is reported stale.\n')" = 0
check "reads a file with no extension" test "$(mkdir -p "$lab/hook" && printf 'the frame wins\n' > "$lab/hook/thoven-doc-size" && bash "$script" "$lab/hook" >/dev/null 2>&1 && echo 0 || echo $?)" = 1
check "scans a tree too big for one argument list" test "$(deep="$lab/big/$(printf 'd%.0s' $(seq 1 200))" && mkdir -p "$deep" && for i in $(seq 1 6000); do printf 'ok line\n' > "$deep/file-$i.md"; done && printf 'the frame wins\n' > "$deep/zz.md" && bash "$script" "$lab/big" >/dev/null 2>&1 && echo 0 || echo $?)" = 1
check "skips archive/" test "$(mkdir -p "$lab/tree/archive" && printf 'ok line\n' > "$lab/tree/SKILL.md" && printf 'the frame wins\n' > "$lab/tree/archive/SKILL.md" && bash "$script" "$lab/tree" >/dev/null 2>&1 && echo 0 || echo $?)" = 0

((failures == 0)) && echo "all passed" || { echo "$failures failed"; exit 1; }
