#!/usr/bin/env bash
# Tests for check-publish-checklist.py: a reference naming a pnpm script the frontend no longer has
# fails, a script that exists passes, and empty input is refused.
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
script="$here/check-publish-checklist.py"
lab="$(mktemp -d)"
trap 'rm -rf "$lab"' EXIT
failures=0

check() {
  local label="$1"; shift
  if "$@"; then printf 'ok   %s\n' "$label"; else printf 'FAIL %s\n' "$label"; ((failures += 1)); fi
}

# A frontend repo at one commit: a package.json with the given scripts and a checklist whose items
# match the fixture references below.
frontend() {
  local dir="$lab/$1" scripts="$2"
  mkdir -p "$dir/docs/Platform/projects/platform-upgrade-and-hosting"
  printf '{ "scripts": %s }\n' "$scripts" > "$dir/package.json"
  cat > "$dir/docs/Platform/projects/platform-upgrade-and-hosting/PUBLISH_CHECKLIST.md" <<'EOF'
## Staging proof

- [ ] **Name the SHA.** One SHA.

## To production

- [ ] **Production harness.** It passes.

## Roll back production

- [ ] **Stop: plan the rollback.** Your go.
EOF
  git -C "$dir" init -q
  git -C "$dir" add -A
  git -C "$dir" -c user.email=t@t -c user.name=t commit -qm fixture
}

# A publish skill whose references run the given pnpm script.
skill() {
  local dir="$lab/$1" run="$2"
  mkdir -p "$dir/references"
  cat > "$dir/references/staging.md" <<EOF
## Steps

1. **Name the SHA.** Run \`pnpm run $run\`. Done when it exits 0.

## Run code on staging
EOF
  cat > "$dir/references/production.md" <<'EOF'
## Steps

9. **Production harness.** Done when it passes.

## Roll back

1. **Stop: plan the rollback.** Done when it prints the ID.

## Changelog
EOF
}

code_of() { python3 "$script" "$1" "$2" HEAD >"$lab/out" 2>&1 && echo 0 || echo $?; }

frontend fe '{ "test:e2e": "e2e run" }'
skill stale test:ghost
skill current test:e2e
skill silent "--silent test:e2e"
skill silentstale "--silent test:ghost"

check "fails a reference naming a deleted script" test "$(code_of "$lab/stale" "$lab/fe")" = 1
check "names the deleted script" grep -q 'test:ghost' "$lab/out"
check "passes a reference naming a script that exists" test "$(code_of "$lab/current" "$lab/fe")" = 0
check "reads the script name after pnpm run --silent" test "$(code_of "$lab/silent" "$lab/fe")" = 0
check "fails a deleted script after pnpm run --silent" test "$(code_of "$lab/silentstale" "$lab/fe")" = 1
check "names the deleted script after --silent" grep -q 'test:ghost' "$lab/out"

mkdir -p "$lab/empty/references"
: > "$lab/empty/references/staging.md"
: > "$lab/empty/references/production.md"
check "refuses empty references" test "$(code_of "$lab/empty" "$lab/fe")" = 2

frontend noscripts '{}'
check "refuses a package.json with no scripts" test "$(code_of "$lab/current" "$lab/noscripts")" = 2

if ((failures)); then echo "$failures failed"; exit 1; fi
echo "all passed"
