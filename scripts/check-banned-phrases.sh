#!/usr/bin/env bash
# check-banned-phrases.sh — find wording that THV-2596 replaced, so it cannot leak back.
#
# The law's "Authority" replaced "Truth order", "the frame wins" and "the Spec is a
# contract"; workspace reads Linear live instead of a snapshot file; docs carry no
# attribution; four skills were retired. Each phrase below is the old wording.
#
# Usage:
#   check-banned-phrases.sh [PATH ...]
#
# With no PATH it scans agent-skills skills/, enforcement/ (except this gate's
# fixtures), the root README, LEARNINGS and AGENTS files, ~/thoven/CLAUDE.md and
# each product repo's CLAUDE.md that exists. archive/ is history and is skipped.
# "Andres ruled" is banned only in the law and CLAUDE.md files (docs carry no
# attribution); LEARNINGS history and skills may still quote it. A PATH may be a
# file or a directory. Exits 1 on a hit, 2 when there is nothing
# to scan: a check that read no line proves nothing.
set -uo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"

patterns=(
  'frame wins'
  'matches the frame'
  'spec is a contract'
  'truth order'
  'PROJECT_SNAPSHOT'
  'Project snapshot'
  '\bsession-memory\b'
  '\bwriting-plans\b'
  '\bimplement-spec\b'
)

files=()
add() {
  local p="$1"
  if [[ -d "$p" ]]; then
    while IFS= read -r f; do files+=("$f"); done < <(find "$p" -type f \( -name '*.md' -o -name '*.py' -o -name '*.sh' -o -name '*.txt' -o -name '*.json' \) -not -path '*/archive/*' -not -path '*/node_modules/*' | sort)
  elif [[ -f "$p" ]]; then
    files+=("$p")
  fi
}
if [[ "$#" -eq 0 ]]; then
  add "$root/skills"
  add "$root/enforcement"
  for f in README.md LEARNINGS.md AGENTS.md; do add "$root/$f"; done
  for f in "$HOME/thoven/CLAUDE.md" "$HOME/thoven/frontend/CLAUDE.md" "$HOME/thoven/backend/CLAUDE.md"; do add "$f"; done
else
  for p in "$@"; do add "$p"; done
fi

lines=0
[[ "${#files[@]}" -gt 0 ]] && lines="$(cat "${files[@]}" | grep -c '')"
if [[ "$lines" -eq 0 ]]; then
  echo "REFUSE nothing to scan (${#files[@]} files, 0 lines)" >&2
  exit 2
fi

joined="$(IFS='|'; echo "${patterns[*]}")"
hits="$(grep -n -i -E "$joined" "${files[@]}" /dev/null 2>/dev/null)"
attributed=()
for f in "${files[@]}"; do
  case "$(basename "$f")" in CLAUDE.md|thoven-law.md) attributed+=("$f") ;; esac
done
if [[ "${#attributed[@]}" -gt 0 ]]; then
  more="$(grep -n -i -F 'Andres ruled' "${attributed[@]}" /dev/null 2>/dev/null)"
  [[ -n "$more" ]] && hits="${hits:+$hits
}$more"
fi
if [[ -n "$hits" ]]; then
  echo "$hits"
  echo "FAIL replaced wording found; point the line at the law's \"Authority\", workspace's references/writing-standard.md or the Session Index instead" >&2
  exit 1
fi
echo "ok ${#files[@]} files, $lines lines, no replaced wording"
