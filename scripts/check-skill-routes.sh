#!/usr/bin/env bash
# check-skill-routes.sh — find dead skill names named inside router skills.
#
# Sibling of check-skill-pointers.sh, which does the same job for file paths.
# A router that names a destination is making a claim, and on 2026-09-19 ten of
# orchestrate's claims named skills that do not exist.
#
# Destinations are written as /name, so extraction is exact rather than a guess
# at which table column holds them. A destination without the slash is not a
# destination, which is what keeps this check honest as the tables change.
#
# Usage:
#   check-skill-routes.sh <file> [<file> ...]
#
# Two catalogs get a different check, because they list skills rather than
# route to them: enforcement/config/skills-invocable.txt (one name per line)
# and skills/dev/workspace/references/development-environment.json (each
# skillPath). Both stayed green while they named retired skills (THV-2201).
# A name fails when assert-retired-skills-not-installable.sh lists it as
# retired and no SKILL.md folder of that name is in this repo. An empty
# catalog or an empty retired list fails too, so the check cannot pass on
# nothing. SKILLS_REPO and RETIRED_SOURCE override the repo and the list.
#
# Workflow mode, `check-skill-routes.sh --workflow <file> [<file> ...]`, reads
# Workflow text: the blocks reference, a ticket's Workflow section, a brief. It
# reads skills only where a Workflow names them, by the line's shape: a step
# ("N. /name: why ..., done when ..." with any indented lines under it), a
# "Moments:" line, and the lines under a "## Moments" or "## Modifiers" heading.
# Checks and prose are never read, so a route (/lessons), a path (/tmp) or a URL
# there is not a skill. Inside those lines every /token is a skill: it must be a
# lowercase name that exists, is not retired, and is listed in
# skills-invocable.txt (INVOCABLE_SOURCE overrides it), because a builder loads
# what the brief names and a blocked skill refuses. Every step, skill or plain,
# ends on a "done when" line, and a list of steps names its lead skill once (a
# "### " block, "Steps" or "Main steps" starts a new list). Each name on a
# "Principles:" line is a principle-<name> skill that is installed; principles
# are not loaded, so they need not be invocable. Text that names no skill
# fails, so the check cannot pass on nothing.
#
# Exits 1 if any destination does not resolve. It indexes global skills and
# enabled plugins only. A project skill under a repo's .agents/skills resolves
# for whoever works in that repo, never for a global routing table.
set -uo pipefail

WORKFLOW=0
[ "${1:-}" = "--workflow" ] && { WORKFLOW=1; shift; }
[ "$#" -ge 1 ] || { echo "Usage: $0 [--workflow] <file> [<file> ...]" >&2; exit 2; }

ROOTS=("$HOME/.claude/skills" "$HOME/.agents/skills" "$HOME/.agents/skills-on-demand"
       "$HOME/.cursor/skills" "$HOME/.codex/skills" "$HOME/.config/devin/skills")

# Built into the CLI, so they have no directory anywhere. The filesystem cannot
# report these and a router may legitimately name them.
BUILTINS="simplify run init loop schedule update-config keybindings-help claude-api
workflow-authoring claude-in-chrome fewer-permission-prompts dataviz"

# Thoven's Next.js route roots. A skill file names these in prose ("`/teacher`
# rendered a 401px emoji"), and nothing in the token itself distinguishes an app
# route from a skill. The list is short and closed, so enumerate it.
APP_ROUTES="teacher student parent admin dev login signup onboarding"

REPO="${SKILLS_REPO:-$(cd "$(dirname "$0")/.." && pwd)}"
RETIRED_SOURCE="${RETIRED_SOURCE:-$REPO/scripts/assert-retired-skills-not-installable.sh}"
INVOCABLE_SOURCE="${INVOCABLE_SOURCE:-$REPO/enforcement/config/skills-invocable.txt}"

# One record per line, read by check_workflow: SKILL, PRINCIPLE, BAD-NAME, NO-DONE
# or TWICE, then a tab and the name or the step's first words.
workflow_records() {
  python3 - "$1" <<'PY'
import re, sys
STEP = re.compile(r"^\s*(?:\*\*)?\d+[.)](?:\*\*)?\s*(.*)$")
TOKEN = re.compile(r"(?:^|(?<=[^A-Za-z0-9_/~]))/([A-Za-z0-9_][A-Za-z0-9_-]*)(?![A-Za-z0-9_/-])")
NAME = re.compile(r"^[a-z][a-z0-9-]*$")
LABEL = re.compile(r"^\s*(?:[-*]\s*)?(?:\*\*)?(Moments|Principles)(?:\*\*)?:\s*(.*)$")
LIST_START = re.compile(r"^\s*(?:#|(?:Main steps|Steps)\s*:?\s*$)")
out = []

def skills(text):
    for token in TOKEN.findall(text):
        out.append(("SKILL" if NAME.match(token) else "BAD-NAME", token))

def close(step, seen):
    if step is None:
        return
    text = " ".join(step)
    if not re.search(r"done when", text, re.I):
        out.append(("NO-DONE", text[:60]))
    skills(text)
    lead = re.match(r"(?:\*\*)?/([a-z][a-z0-9-]*)", step[0])
    if lead:
        if lead.group(1) in seen:
            out.append(("TWICE", lead.group(1)))
        seen.add(lead.group(1))

step, seen, section = None, set(), ""
for line in open(sys.argv[1], encoding="utf-8").read().splitlines():
    if step is not None and line[:1].isspace() and line.strip() and not STEP.match(line):
        step.append(line.strip())
        continue
    close(step, seen)
    step = None
    if re.match(r"^##\s", line):
        section = line[3:].strip()
    if LIST_START.match(line):
        seen = set()
    m = STEP.match(line)
    label = LABEL.match(line)
    if m:
        step = [m.group(1)]
    elif label and label.group(1) == "Principles":
        for name in re.split(r"\s*,\s*", label.group(2).strip().rstrip(".")):
            if name:
                out.append(("PRINCIPLE" if NAME.match(name) else "BAD-NAME", name))
    elif label or section in ("Moments", "Modifiers"):
        skills(line)
close(step, seen)
for kind, value in out:
    print(f"{kind}\t{value}")
PY
}

retired_names() {
  [ -f "$RETIRED_SOURCE" ] && grep -oE '"skills/dev/[a-z0-9-]+/SKILL\.md"' "$RETIRED_SOURCE" | cut -d/ -f3 | sort -u
}

check_catalog() {
  local file="$1" names retired name hits=0 count
  if [[ "$file" == *.json ]]; then
    names="$(jq -r '.. | objects | .skillPath? | strings' "$file" | while read -r p; do basename "$(dirname "$p")"; done | grep -vxF . | sort -u)"
  else
    names="$(sed 's/#.*//; s/[[:space:]]//g' "$file" | grep -v '^$' | sort -u)"
  fi
  retired="$(retired_names)"
  [ -n "$names" ] || { printf 'FAIL  no skill names in %s\n' "${file/#$HOME/~}"; return 1; }
  [ -n "$retired" ] || { printf 'FAIL  no retired names read from %s\n' "${RETIRED_SOURCE/#$HOME/~}"; return 1; }
  while read -r name; do
    grep -qxF "$name" <<<"$retired" || continue
    [ -n "$(find "$REPO/skills" -path "*/$name/SKILL.md" 2>/dev/null | head -1)" ] && continue
    printf 'RETIRED %-42s %s\n' "/$name" "${file/#$HOME/~}"
    hits=1
  done <<<"$names"
  count="$(wc -l <<<"$names" | tr -d ' ')"
  [ "$hits" -eq 0 ] && printf 'ok    %-44s %s\n' "no retired skill in $count names" "${file/#$HOME/~}"
  return "$hits"
}

index="$(mktemp)"; trap 'rm -f "$index"' EXIT
printf '%s\n' $BUILTINS $APP_ROUTES >> "$index"
for r in "${ROOTS[@]}"; do
  [ -d "$r" ] || continue
  # depth 4 reaches ~/.claude/skills/synced/<id>/<name>/SKILL.md, which holds
  # skills a session lists but a depth-2 walk never sees.
  find "$r" -maxdepth 4 -name SKILL.md 2>/dev/null | while read -r f; do basename "$(dirname "$f")"; done
done >> "$index"
# Plugin skills index on presence, not on enablement. Enablement lives in more
# than one place: anthropic-skills is live in a session without appearing in
# settings.json enabledPlugins, and filtering on that file called two working
# destinations dead. A false alive costs nothing here. A false dead gets a
# working route deleted.
find "$HOME/.claude/plugins" -path "*/skills/*" -name SKILL.md 2>/dev/null | while read -r f; do
  d="$(dirname "$f")"; name="$(basename "$d")"
  rel="${f#"$HOME/.claude/plugins/"}"
  if [[ "$rel" == cache/* ]]; then
    # cache/<marketplace>/<plugin>/<version>/skills/[<group>/]<name>: a plugin may nest skills in groups.
    plugin="$(cut -d/ -f3 <<<"$rel")"
  else
    up="$(dirname "$(dirname "$d")")"
    case "$(basename "$up")" in [0-9]*.[0-9]*) up="$(dirname "$up")" ;; esac
    plugin="$(basename "$up")"
  fi
  printf '%s\n%s:%s\n' "$name" "$plugin" "$name"
done >> "$index"
sort -u -o "$index" "$index"

# A name in the retired list is cut unless a SKILL.md folder of that name is in
# this repo, the same reading check_catalog uses.
check_workflow() {
  local file="$1" text records names retired invocable name kind bad=0
  text="${file/#$HOME/~}"
  [ -f "$file" ] || { printf 'FAIL  no such file: %s\n' "$text"; return 1; }
  records="$(workflow_records "$file")"
  names="$(grep '^SKILL' <<<"$records" | cut -f2 | sort -u)"
  [ -n "$names" ] || { printf 'FAIL  no skill named in %s\n' "$text"; return 1; }
  retired="$(retired_names)"
  [ -n "$retired" ] || { printf 'FAIL  no retired names read from %s\n' "${RETIRED_SOURCE/#$HOME/~}"; return 1; }
  invocable="$([ -f "$INVOCABLE_SOURCE" ] && sed 's/#.*//; s/[[:space:]]//g' "$INVOCABLE_SOURCE" | grep -v '^$')"
  [ -n "$invocable" ] || { printf 'FAIL  no skill names in %s\n' "${INVOCABLE_SOURCE/#$HOME/~}"; return 1; }
  while read -r name; do
    if grep -qxF "$name" <<<"$retired" && [ -z "$(find "$REPO/skills" -path "*/$name/SKILL.md" 2>/dev/null | head -1)" ]; then
      printf 'RETIRED %-42s %s\n' "/$name" "$text"; bad=1
    elif ! grep -qxF "$name" "$index"; then
      printf 'DEAD  %-44s %s\n' "/$name" "$text"; bad=1
    elif ! grep -qxF "$name" <<<"$invocable"; then
      printf 'NOT-INVOCABLE %-35s %s\n' "/$name" "$text"; bad=1
    else
      printf 'ok    %-44s %s\n' "/$name" "$text"
    fi
  done <<<"$names"
  while IFS=$'\t' read -r kind name; do
    case "$kind" in
      PRINCIPLE)
        name="principle-${name#principle-}"
        if grep -qxF "$name" "$index"; then printf 'ok    %-44s %s\n' "$name" "$text"
        else printf 'NO-PRINCIPLE %-36s %s\n' "$name" "$text"; bad=1; fi ;;
      BAD-NAME) printf 'BAD-NAME %-40s %s\n' "/$name" "$text"; bad=1 ;;
      NO-DONE) printf 'NO-DONE  step "%s" has no "done when"  %s\n' "$name" "$text"; bad=1 ;;
      TWICE) printf 'TWICE %-43s %s\n' "/$name" "$text"; bad=1 ;;
    esac
  done < <(grep -v '^SKILL' <<<"$records")
  return "$bad"
}

dead=0
if [ "$WORKFLOW" -eq 1 ]; then
  for file in "$@"; do check_workflow "$file" || dead=1; done
  [ "$dead" -eq 0 ] && echo "every workflow skill resolves and can be invoked" || echo "workflow names a skill the builder cannot load"
  exit $dead
fi
for file in "$@"; do
  [ -f "$file" ] || { printf 'FAIL  no such file: %s\n' "$file"; dead=1; continue; }
  case "$(basename "$file")" in
    skills-invocable.txt|development-environment.json) check_catalog "$file" || dead=1; continue ;;
  esac
  while read -r name; do
    [ -n "$name" ] || continue
    if grep -qxF "$name" "$index"; then
      printf 'ok    %-44s %s\n' "/$name" "${file/#$HOME/~}"
    else
      printf 'DEAD  %-44s %s\n' "/$name" "${file/#$HOME/~}"
      dead=1
    fi
  done < <(
    if [[ "$file" == *.json ]]; then
      jq -r '.questions.destination.criteria | if type=="object" then keys[] else empty end' "$file" | sort -u
    else
      # A trailing space makes an end-of-line destination match the same rule as
      # a mid-line one. A destination is never followed by a slash, which is what
      # separates /deslop from a path segment like ~/mama-frontend/app.
      sed 's|$| |' "$file" \
        | grep -ohE '(^|[^A-Za-z0-9_/<>~.-])/[a-z][a-z0-9-]*(:[a-z][a-z0-9-]*)?[^A-Za-z0-9_:/-]' \
        | grep -oE '/[a-z][a-z0-9:-]*' | sed 's|^/||' | sort -u
    fi
  )
done

# The orchestrate schemas are per-repo slices of one index. Only the destination
# question names skills; the class questions are checked against
# workflow-blocks.md by scripts/workflow-blocks.py. Every schema key has
# a row in the index, and every index row is a key in at least one sibling
# schema. An empty schema or an empty index fails, so the check cannot pass on
# nothing.
slash_names() {
  sed 's|$| |' "$1" \
    | grep -ohE '(^|[^A-Za-z0-9_/<>~.-])/[a-z][a-z0-9-]*(:[a-z][a-z0-9-]*)?[^A-Za-z0-9_:/-]' \
    | grep -oE '/[a-z][a-z0-9:-]*' | sed 's|^/||' | sort -u
}
schema_keys() {
  jq -r '.questions.destination.criteria | if type=="object" then keys[] else empty end' "$@" | sort -u
}
for file in "$@"; do
  case "$(basename "$file")" in orchestrate-*.json) ;; *) continue ;; esac
  [ -f "$file" ] || continue
  base="$(basename "$file" .json)"
  md="$(dirname "$file")/../../skills/dev/orchestrate/references/skill-index.md"
  [ -f "$md" ] || { printf 'FAIL  no skill index for %s\n' "$file"; dead=1; continue; }
  keys="$(schema_keys "$file")"
  union="$(schema_keys "$(dirname "$file")"/orchestrate-*.json)"
  rows="$(slash_names "$md")"
  [ -n "$keys" ] || { printf 'FAIL  no keys in %s\n' "$file"; dead=1; continue; }
  [ -n "$rows" ] || { printf 'FAIL  no skills in %s\n' "${md##*/}"; dead=1; continue; }
  only_json="$(comm -23 <(printf '%s\n' "$keys") <(printf '%s\n' "$rows"))"
  only_md="$(comm -13 <(printf '%s\n' "$union") <(printf '%s\n' "$rows"))"
  if [ -n "$only_json" ]; then
    printf 'DRIFT schema-only %s\n' $only_json | sed "s|^|  |"; dead=1
  fi
  if [ -n "$only_md" ]; then
    printf 'DRIFT index-only %s\n' $only_md | sed "s|^|  |"; dead=1
  fi
  [ -z "$only_json$only_md" ] && printf 'ok    %-44s keys in %s, rows in a schema\n' "$base" "${md##*/}"
done

printf '\n%s skills indexed across %s roots\n' "$(wc -l < "$index" | tr -d ' ')" "${#ROOTS[@]}"
[ "$dead" -eq 0 ] && echo "every destination resolves" || echo "unreachable destinations above. A project skill in one worktree cannot be named by a global table."
exit $dead
