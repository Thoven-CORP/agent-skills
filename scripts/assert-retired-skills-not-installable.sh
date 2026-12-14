#!/usr/bin/env bash
# Fail if a retired Thoven skill is installable again.
# npx skills discovers any SKILL.md in this repo (including archive/).
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
fail=0

must_not_exist=(
  "skills/dev/brainstorm/SKILL.md"
  "skills/dev/investigate/SKILL.md"
  "skills/dev/dev/SKILL.md"
  "skills/dev/codebase-memory/SKILL.md"
  "skills/dev/dialkit/SKILL.md"
  "skills/dev/thoven-rails-security/SKILL.md"
  "skills/dev/thoven-db-migration-security/SKILL.md"
  "skills/dev/herdr/SKILL.md"
  "skills/dev/feature-orchestrator/SKILL.md"
  "skills/dev/design-workflow-outline/SKILL.md"
  "skills/dev/building-thoven-ui/SKILL.md"
  "skills/dev/future-improvements/SKILL.md"
  "skills/dev/meta/SKILL.md"
  "skills/dev/verify/SKILL.md"
  "skills/dev/test-audit/SKILL.md"
  "skills/dev/investigate-thoven/SKILL.md"
  "skills/dev/remote-check/SKILL.md"
  "skills/dev/verify-this/SKILL.md"
  "skills/dev/qa-flow/SKILL.md"
  "skills/dev/qa/SKILL.md"
  "skills/dev/dogfood/SKILL.md"
  "skills/dev/preflight/SKILL.md"
  "skills/dev/no-mistakes/SKILL.md"
  "skills/dev/test-master/SKILL.md"
  "skills/dev/doc-freshness/SKILL.md"
  "skills/dev/cco-audit/SKILL.md"
  # THV-2338: cut or merged away by the skill directory (2026-12-02)
  "skills/dev/accessibility-check/SKILL.md"
  "skills/dev/api-endpoint/SKILL.md"
  "skills/dev/better-motion/SKILL.md"
  "skills/dev/better-writing/SKILL.md"
  "skills/dev/brainstorming/SKILL.md"
  "skills/dev/break/SKILL.md"
  "skills/dev/build-review-interface/SKILL.md"
  "skills/dev/dispatching-parallel-agents/SKILL.md"
  "skills/dev/executing-plans/SKILL.md"
  "skills/dev/feature-ledger/SKILL.md"
  "skills/dev/figure-it-out/SKILL.md"
  "skills/dev/frontend-handover/SKILL.md"
  "skills/dev/full-send/SKILL.md"
  "skills/dev/full-stop/SKILL.md"
  "skills/dev/grilling/SKILL.md"
  "skills/dev/humanizer/SKILL.md"
  "skills/dev/javascript-pro/SKILL.md"
  "skills/dev/make-pr-easy-to-review/SKILL.md"
  "skills/dev/mobile-audit/SKILL.md"
  "skills/dev/motion/SKILL.md"
  "skills/dev/motion-react/SKILL.md"
  "skills/dev/next-best-practices/SKILL.md"
  "skills/dev/next-cache-components/SKILL.md"
  "skills/dev/no-ai-slop/SKILL.md"
  "skills/dev/pr/SKILL.md"
  "skills/dev/product-strategy-brainstorming/SKILL.md"
  "skills/dev/react-expert/SKILL.md"
  "skills/dev/requesting-code-review/SKILL.md"
  "skills/dev/review/SKILL.md"
  "skills/dev/review-and-ship/SKILL.md"
  "skills/dev/review-bugbot/SKILL.md"
  "skills/dev/review-security/SKILL.md"
  "skills/dev/rspec-map/SKILL.md"
  "skills/dev/safe-migrate/SKILL.md"
  "skills/dev/security-review/SKILL.md"
  "skills/dev/security-reviewer/SKILL.md"
  "skills/dev/sol-loop/SKILL.md"
  "skills/dev/subagent-creator/SKILL.md"
  "skills/dev/subagent-driven-development/SKILL.md"
  "skills/dev/systematic-debugging/SKILL.md"
  "skills/dev/tdd/SKILL.md"
  "skills/dev/test-driven-development/SKILL.md"
  "skills/dev/thoven-browser-security/SKILL.md"
  "skills/dev/thoven-coppa-vpc-contracts/SKILL.md"
  "skills/dev/thoven-email-system/SKILL.md"
  "skills/dev/thoven-security-contracts/SKILL.md"
  "skills/dev/transitions-polish/SKILL.md"
  "skills/dev/transitions-ui-generation/SKILL.md"
  "skills/dev/verification-before-completion/SKILL.md"
  "skills/dev/wireframe/SKILL.md"
  "skills/dev/wizard/SKILL.md"
  # THV-2339: its only job was the flag step the law no longer allows without a product purpose
  "skills/dev/feature-flag-creator/SKILL.md"
)

echo "assert-retired-skills-not-installable"
for rel in "${must_not_exist[@]}"; do
  if [[ -f "$root/$rel" ]]; then
    echo "FAIL  live path is back: $rel"
    fail=1
  else
    echo "ok    absent $rel"
  fi
done

if [[ -d "$root/archive" ]]; then
  while IFS= read -r f; do
    echo "FAIL  installer-visible SKILL.md under archive/: ${f#"$root/"}"
    fail=1
  done < <(find "$root/archive" -name SKILL.md -type f)
fi

# A retired skill from a third-party source stays installed globally until removed.
retired_names=(
  writing-plans implement-spec ask-matt session-memory
)
for rel in "${must_not_exist[@]}"; do
  [[ "$rel" == skills/dev/*/SKILL.md ]] || continue
  name="${rel#skills/dev/}"
  retired_names+=("${name%/SKILL.md}")
done
installed="${SKILLS_HOME:-$HOME/.agents/skills}"
if [[ -d "$installed" ]]; then
  for name in "${retired_names[@]}"; do
    if [[ -e "$installed/$name" || -L "$installed/$name" ]]; then
      echo "FAIL  retired skill still installed: $installed/$name (run: npx skills@latest remove $name -g -y)"
      fail=1
    fi
  done
else
  echo "REFUSE  no install dir at $installed: a check that read nothing proves nothing"
  exit 2
fi

if [[ "$fail" -ne 0 ]]; then
  echo "A retired skill is in the repo or installed. In the repo: a merge restored it; delete the live SKILL.md (keep archive/…/SKILL.md.archived). Installed: run the npx skills remove line above."
  exit 1
fi
echo "ok    archive has no SKILL.md; retired live paths are gone"
