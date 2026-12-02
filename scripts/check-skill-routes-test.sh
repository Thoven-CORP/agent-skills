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
schema() { jq -n --arg id "$1" '{id: $id, questions: {destination: {criteria: ($ARGS.positional | map({(.): "x"}) | add // {})}, kind: {criteria: {build: "x", fix: "x"}}}}' --args "${@:2}"; }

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
check "keys of a question other than destination are not read as skills" run "$fe" "$be"

# Workflow mode: a step names "/skill: why ..., done when ...". Fixture skills:
# alpha is installed and invocable, beta is installed but blocked, gone is cut.
printf 'alpha\ndelta\nalpha_\n' >"$INVOCABLE_SOURCE"
printf 'must_not_exist=(\n  "skills/dev/gone/SKILL.md"\n  "skills/dev/dev/SKILL.md"\n)\n' >"$RETIRED_SOURCE"
for s in gone delta dev alpha_ principle-lever; do mkdir -p "$HOME/.claude/skills/$s"; : >"$HOME/.claude/skills/$s/SKILL.md"; done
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
printf '## a-block\n\n1. /alpha: why the frame is read, done when it is named.\n2. Build the card, done when the lab shows it.\n3. /delta: why it is checked, done when the report says so.\n' >"$wf"
check "workflow: passes a valid block" wrun "$wf"
: >"$RETIRED_SOURCE.empty"
check "workflow: refuses an empty retired list" fails env RETIRED_SOURCE="$RETIRED_SOURCE.empty" bash "$script" --workflow "$wf"

# Skills are read by a line's shape: steps, Moments, Principles. Checks and prose
# hold routes, paths and URLs, which are not skills.
step1='1. /alpha: why the cause is found, done when it is named.'
for text in 'CHECK: the /lessons page renders.' 'CHECK: writes the log to /tmp' 'CHECK: `curl -s "${BASE_URL}/health"`' 'Checks\n- Exit 1: GET /api/health returns 200, and /marketplace lists teachers.'; do
  printf '%s\n%b\n' "$step1" "$text" >"$wf"
  check "workflow: a Check line is not read for skills ($text)" wrun "$wf"
done
for step in '2. /Alpha: why, done when it runs.' '2./gone: why, done when it runs.' '2. a gate (e.g./gone), done when it runs.' '2. /dev: why, done when it runs.' '2. Open /teacher, done when it renders.' '2. /alpha_: why, done when it runs.'; do
  printf '%s\n%s\n' "$step1" "$step" >"$wf"
  check "workflow: refuses a step naming a skill that is not a lowercase routed name ($step)" fails wrun "$wf"
done
printf '%s\n2. /Alpha: why, done when it runs.\n' "$step1" >"$wf"
check "workflow: names the upper-case skill" grep -q '^BAD-NAME /Alpha' <<<"$(wrun "$wf")"
printf '%s\nMoments: copy changes → /gone\n' "$step1" >"$wf"
check "workflow: refuses a cut skill on the Moments line" fails wrun "$wf"

printf '%s\nPrinciples: lever, principle-made-up\n' "$step1" >"$wf"
check "workflow: refuses a principle with no principle skill" fails wrun "$wf"
check "workflow: names the missing principle" grep -q '^NO-PRINCIPLE principle-made-up' <<<"$(wrun "$wf")"
printf '%s\nPrinciples: lever\n' "$step1" >"$wf"
check "workflow: passes an installed principle that is not invocable" wrun "$wf"

printf '1. /alpha\n' >"$wf"
check "workflow: refuses a skill step with no done line" fails wrun "$wf"
printf '%s\n2. Build the card.\n' "$step1" >"$wf"
check "workflow: refuses a plain step with no done line" fails wrun "$wf"
printf '%s\n2. Build the card, then read it in the lab,\n   done when every state renders.\n' "$step1" >"$wf"
check "workflow: reads a done line wrapped onto the next line" wrun "$wf"

printf '%s\n2. /delta: why, done when it runs.\n3. /alpha: why again, done when it runs.\n' "$step1" >"$wf"
check "workflow: refuses a Steps list naming a skill twice" fails wrun "$wf"
check "workflow: names the repeated skill" grep -q '^TWICE /alpha' <<<"$(wrun "$wf")"
printf '### a\n%s\n### b\n%s\nSteps\n%s\nMain steps\n%s\n' "$step1" "$step1" "$step1" "$step1" >"$wf"
check "workflow: a skill may lead a step once in each block or list" wrun "$wf"

: >"$INVOCABLE_SOURCE"
check "workflow: refuses an empty invocable list" fails wrun "$wf"

[ "$failures" -eq 0 ] && echo "all passed" || echo "$failures failed"
exit "$failures"
