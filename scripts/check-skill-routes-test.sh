#!/usr/bin/env bash
# Tests for the catalog check in check-skill-routes.sh against throwaway files.
set -uo pipefail

script="$(cd "$(dirname "$0")" && pwd)/check-skill-routes.sh"
lab="$(mktemp -d)"
trap 'rm -rf "$lab"' EXIT
failures=0

export HOME="$lab/home" SKILLS_REPO="$lab/repo" RETIRED_SOURCE="$lab/retired.sh"
mkdir -p "$HOME" "$SKILLS_REPO/skills/dev/live" "$lab/a" "$lab/b"
: >"$SKILLS_REPO/skills/dev/live/SKILL.md"
printf 'must_not_exist=(\n  "skills/dev/gone/SKILL.md"\n)\n' >"$RETIRED_SOURCE"

check() {
  local label="$1"; shift
  if "$@" >/dev/null 2>&1; then printf 'ok   %s\n' "$label"; else printf 'FAIL %s\n' "$label"; ((failures += 1)); fi
}
fails() { ! "$@"; }
run() { bash "$script" "$@"; }

inv="$lab/a/skills-invocable.txt"
env_json="$lab/b/development-environment.json"

: >"$inv"
check "refuses an empty skills-invocable.txt" fails run "$inv"
printf '# only a comment\n\n' >"$inv"
check "refuses a skills-invocable.txt with only comments" fails run "$inv"

printf 'live\ntdd\n' >"$inv"
check "passes a list of live and third-party names" run "$inv"
printf 'live\ngone\n' >"$inv"
check "fails a list that names a retired skill" fails run "$inv"
check "names the retired skill" grep -q '^RETIRED /gone' <<<"$(run "$inv")"

: >"$RETIRED_SOURCE.empty"
check "refuses an empty retired list" fails env RETIRED_SOURCE="$RETIRED_SOURCE.empty" bash "$script" "$inv"
check "refuses a missing retired list" fails env RETIRED_SOURCE="$lab/none.sh" bash "$script" "$inv"

mkdir -p "$SKILLS_REPO/skills/other/gone"; : >"$SKILLS_REPO/skills/other/gone/SKILL.md"
check "passes a retired name that has a skill folder in the repo" run "$inv"
rm -rf "$SKILLS_REPO/skills/other"

echo '{}' >"$env_json"
check "refuses a development-environment.json with no skillPath" fails run "$env_json"
echo '{"a":{"skills":[{"skillPath":"skills/dev/live/SKILL.md"},{"skillPath":null}]}}' >"$env_json"
check "passes a skillPath of a live skill" run "$env_json"
echo '{"a":{"skills":[{"skillPath":"cursor-team-kit/skills/gone/SKILL.md"}]}}' >"$env_json"
check "fails a skillPath that names a retired skill" fails run "$env_json"

[ "$failures" -eq 0 ] && echo "all passed" || echo "$failures failed"
exit "$failures"
