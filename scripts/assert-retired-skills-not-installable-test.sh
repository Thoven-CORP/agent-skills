#!/usr/bin/env bash
# Tests for assert-retired-skills-not-installable.sh: a retired skill installed fails it, a clean install dir passes.
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
script="$here/assert-retired-skills-not-installable.sh"
lab="$(mktemp -d)"
trap 'rm -rf "$lab"' EXIT
failures=0

check() {
  local label="$1"; shift
  if "$@"; then printf 'ok   %s\n' "$label"; else printf 'FAIL %s\n' "$label"; ((failures += 1)); fi
}

code_with_home() {
  SKILLS_HOME="$1" bash "$script" >/dev/null 2>&1 && echo 0 || echo $?
}

mkdir -p "$lab/clean/debug"
check "a clean install dir passes" test "$(code_with_home "$lab/clean")" = 0
for name in writing-plans implement-spec meta ask-matt; do
  mkdir -p "$lab/dirty-$name/$name" "$lab/dirty-$name/debug"
  check "an installed $name fails" test "$(code_with_home "$lab/dirty-$name")" = 1
done
check "a missing install dir is refused" test "$(code_with_home "$lab/missing")" = 2

[[ "$failures" -eq 0 ]]
