#!/usr/bin/env bash
# build-plugins.py must refuse empty input, an unknown skill and a skill in two departments.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
fail=0
expect_refusal() {
  if PLUGINS_CONFIG="$tmp/c.json" python3 "$here/build-plugins.py" --check >/dev/null 2>&1; then
    echo "FAIL: $1 was accepted"; fail=1
  else
    echo "ok: $1 refused"
  fi
}
echo '{"marketplace":{"name":"t","owner":{"name":"t"}},"departments":[]}' > "$tmp/c.json"
expect_refusal "empty department list"
echo '{"marketplace":{"name":"t","owner":{"name":"t"}},"departments":[{"name":"a","description":"d","skills":[]}]}' > "$tmp/c.json"
expect_refusal "department with no skills"
echo '{"marketplace":{"name":"t","owner":{"name":"t"}},"departments":[{"name":"a","description":"d","skills":["dev/no-such-skill"]}]}' > "$tmp/c.json"
expect_refusal "unknown skill"
echo '{"marketplace":{"name":"t","owner":{"name":"t"}},"departments":[{"name":"a","description":"d","skills":["dev/debug"]},{"name":"b","description":"d","skills":["dev/debug"]}]}' > "$tmp/c.json"
expect_refusal "skill in two departments"
echo '{"marketplace":{"name":"t","owner":{"name":"t"}},"departments":[{"name":"a","description":"d","skills":["dev/debug"]}],"upstream":[{"name":"x","repo":"no-slash","description":"d"}]}' > "$tmp/c.json"
expect_refusal "upstream entry without owner/repo"
exit $fail
