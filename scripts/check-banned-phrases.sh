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
# With no PATH it scans this repo's skills/, enforcement/ and root README,
# LEARNINGS and AGENTS files. At land, pass ~/thoven/CLAUDE.md and each product
# tree's CLAUDE.md and .cursor/skills/ as PATHs. archive/ is history and is
# skipped. Every text file is read, whatever its extension (grep -I skips binaries).
# "Andres ruled" is banned only in the law, CLAUDE.md, DESIGN.md and any .md under a
# design/ directory (docs carry no attribution); LEARNINGS history and skills may
# still quote it. A PATH may be a
# file or a directory. Exits 1 on a hit, 2 when there is nothing
# to scan: a check that read no line proves nothing.
set -uo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"

patterns=(
  'frame wins'
  'matches (the|its) (Paper )?frame'
  'named in Rulings'
  'AGENTS_INDEX'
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
    while IFS= read -r f; do grep -Iq . "$f" 2>/dev/null && files+=("$f"); done < <(find -L "$p" -type f -not -path '*/archive/*' -not -path '*/node_modules/*' -not -path '*/.git/*' | sort)
  elif [[ -f "$p" ]]; then
    files+=("$p")
  fi
}
if [[ "$#" -eq 0 ]]; then
  add "$root/skills"
  add "$root/enforcement"
  for f in README.md LEARNINGS.md AGENTS.md; do add "$root/$f"; done
else
  for p in "$@"; do add "$p"; done
fi

lines=0
# File lists go through xargs: a whole tree of vendored skills overflows the argument limit.
list() { printf '%s\0' "$@"; }
[[ "${#files[@]}" -gt 0 ]] && lines="$(list "${files[@]}" | xargs -0 cat | grep -c '')"
if [[ "$lines" -eq 0 ]]; then
  echo "REFUSE nothing to scan (${#files[@]} files, 0 lines)" >&2
  exit 2
fi

joined="$(IFS='|'; echo "${patterns[*]}")"
hits="$(list "${files[@]}" | xargs -0 grep -n -I -i -E "$joined" /dev/null 2>/dev/null)"
attributed=()
for f in "${files[@]}"; do
  case "$(basename "$f")" in CLAUDE.md|thoven-law.md|DESIGN.md) attributed+=("$f") ;; esac
  case "$f" in */design/*.md) attributed+=("$f") ;; esac
done
if [[ "${#attributed[@]}" -gt 0 ]]; then
  more="$(list "${attributed[@]}" | xargs -0 grep -n -i -F 'Andres ruled' /dev/null 2>/dev/null)"
  [[ -n "$more" ]] && hits="${hits:+$hits
}$more"
fi
if [[ -n "$hits" ]]; then
  echo "$hits"
  echo "FAIL replaced wording found; point the line at the law's \"Authority\", workspace's references/writing-standard.md or the Session Index instead" >&2
  exit 1
fi
echo "ok ${#files[@]} files, $lines lines, no replaced wording"
