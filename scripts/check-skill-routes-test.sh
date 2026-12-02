#!/usr/bin/env bash
# Tests for the catalog and workflow checks in check-skill-routes.sh against throwaway files.
set -uo pipefail

script="$(cd "$(dirname "$0")" && pwd)/check-skill-routes.sh"
lab="$(mktemp -d)"
trap 'rm -rf "$lab"' EXIT
failures=0

export HOME="$lab/home" SKILLS_REPO="$lab/repo" RETIRED_SOURCE="$lab/retired.sh" INVOCABLE_SOURCE="$lab/invocable.txt"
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

schemas="$SKILLS_REPO/evals/schemas" index_dir="$SKILLS_REPO/skills/dev/orchestrate/references"
mkdir -p "$schemas" "$index_dir" "$HOME/.claude/skills/alpha" "$HOME/.claude/skills/beta"
: >"$HOME/.claude/skills/alpha/SKILL.md"; : >"$HOME/.claude/skills/beta/SKILL.md"
index="$index_dir/skill-index.md" fe="$schemas/orchestrate-frontend.json" be="$schemas/orchestrate-backend.json"
schema() { jq -n --arg id "$1" '{id: $id, questions: {destination: {criteria: ($ARGS.positional | map({(.): "x"}) | add // {})}, workflow: {criteria: {"blk-a": "x", "blk-b": "x", none: "x"}}}}' --args "${@:2}"; }
blocks="$index_dir/workflow-blocks.md"; printf '### blk-a\n\n### blk-b\n' >"$blocks"

printf '| `/alpha` |\n| `/beta` |\n' >"$index"
schema orchestrate-frontend alpha beta >"$fe"; schema orchestrate-backend alpha >"$be"
check "passes schemas that slice the index" run "$fe" "$be"
: >"$index"
check "refuses an empty skill index" fails run "$fe" "$be"
printf '| `/alpha` |\n| `/beta` |\n' >"$index"
schema orchestrate-backend >"$be"
check "refuses a schema with no keys" fails run "$fe" "$be"
schema orchestrate-backend alpha gamma >"$be"
check "fails a schema key with no index row" fails run "$fe" "$be"
schema orchestrate-frontend alpha >"$fe"; schema orchestrate-backend alpha >"$be"
check "fails an index row in no schema" fails run "$fe" "$be"
check "names the index-only row" grep -q 'DRIFT index-only beta' <<<"$(run "$fe" "$be")"

schema orchestrate-frontend alpha beta >"$fe"; schema orchestrate-backend alpha >"$be"
check "workflow question keys are not read as skills" run "$fe" "$be"
printf '### blk-a\n### blk-b\n### blk-c\n' >"$blocks"
check "fails a block in no schema's workflow question" fails run "$fe" "$be"
check "names the blocks-only block" grep -q 'DRIFT blocks-only block blk-c' <<<"$(run "$fe" "$be")"
printf '### blk-a\n' >"$blocks"
check "fails a workflow key with no block" fails run "$fe" "$be"
: >"$blocks"
check "refuses an empty blocks file" fails run "$fe" "$be"
printf '### blk-a\n### blk-b\n' >"$blocks"
check "passes when workflow keys match the blocks" run "$fe" "$be"

# Workflow mode: a step names "/skill: why ..., done when ...". Fixture skills:
# alpha is installed and invocable, beta is installed but blocked, gone is cut.
printf 'alpha\n' >"$INVOCABLE_SOURCE"
mkdir -p "$HOME/.claude/skills/gone"; : >"$HOME/.claude/skills/gone/SKILL.md"
wf="$lab/workflow.md"
wrun() { bash "$script" --workflow "$@"; }

: >"$wf"
check "workflow: refuses an empty Workflow" fails wrun "$wf"
printf '1. Build the card, then check it.\nA route /lab/card and /teacher are not skills.\n' >"$wf"
check "workflow: refuses text that names no skill" fails wrun "$wf"
printf '1. /alpha: why the frame is read, done when it is named.\n2. /gone: why, done when.\n' >"$wf"
check "workflow: refuses a cut skill" fails wrun "$wf"
check "workflow: names the cut skill" grep -q '^RETIRED /gone' <<<"$(wrun "$wf")"
printf '1. /alpha: why the frame is read, done when it is named.\n2. /beta: why, done when.\n' >"$wf"
check "workflow: refuses a skill that exists but cannot be model-invoked" fails wrun "$wf"
check "workflow: names the blocked skill" grep -q '^NOT-INVOCABLE /beta' <<<"$(wrun "$wf")"
printf '1. /alpha: why the frame is read, done when it is named.\n2. /nowhere: why, done when.\n' >"$wf"
check "workflow: refuses a skill that does not exist" fails wrun "$wf"
printf '## a-block\n\n1. /alpha: why the frame is read, done when it is named.\n2. Build the card.\n3. /alpha: why it is read again, done when the report says so.\n' >"$wf"
check "workflow: passes a valid block" wrun "$wf"
: >"$INVOCABLE_SOURCE"
check "workflow: refuses an empty invocable list" fails wrun "$wf"

[ "$failures" -eq 0 ] && echo "all passed" || echo "$failures failed"
exit "$failures"
