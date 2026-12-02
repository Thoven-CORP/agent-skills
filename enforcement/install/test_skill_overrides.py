#!/usr/bin/env python3
"""The pstack overrides land through reapply-skill-patches.py and carry no Cursor wiring.

Runs the hook against a fixture HOME under /tmp; never touches the real HOME.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ENFORCEMENT = Path(__file__).resolve().parents[1]
HOOK = ENFORCEMENT / "hooks" / "reapply-skill-patches.py"
OVERRIDES = ENFORCEMENT / "skill-overrides"
COMMENT_SICKO = ENFORCEMENT / "agents" / "comment-sicko.md"
FLAG = "disable-model-invocation: true\n"

# Skill -> text its override must carry (THV-2338 unit C).
PSTACK = {
    "arena": "~/.claude/pstack-models.md",
    "swarm": "~/.claude/pstack-models.md",
    "interrogate": "~/.claude/pstack-models.md",
    "thermo-nuclear-review": "review bots or people",
    "no-comments": 'subagent_type: "comment-sicko"',
    "show-me-your-work": "~/.claude/projects/<slug>/<session>.jsonl",
    "reflect": "~/.claude/projects/<slug>/<session>.jsonl",
}

# Cursor model files, Cursor-only Task fields, Cursor transcripts and Cursor review internals.
CURSOR = re.compile(
    r"pstack-models\.mdc|~/\.cursor/|generalPurpose|run_in_background|readonly|"
    r"environment: \"|cloud_base_branch|file_attachments|agent-transcripts|BugBot|"
    r"`Task`|Task tool|Task call|feature-gate|feature gate"
)


def strip_flag(text):
    return text.replace(FLAG, "", 1)


def run(home):
    out = subprocess.run(
        [sys.executable, "-I", str(HOOK)], env={"HOME": str(home), "PATH": "/usr/bin:/bin"},
        capture_output=True, text=True, check=True,
    )
    return out.stdout


tmp = Path(tempfile.mkdtemp(prefix="skill-overrides.", dir="/tmp"))
try:
    home = tmp / "home"
    (home / ".claude" / "skill-overrides").mkdir(parents=True)
    for name in PSTACK:
        src = OVERRIDES / f"{name}.SKILL.md"
        assert src.is_file(), f"missing override {src}"
        text = src.read_text(encoding="utf-8")
        assert PSTACK[name] in text, f"{name}: override lacks {PSTACK[name]!r}"
        hits = CURSOR.findall(text)
        assert not hits, f"{name}: Cursor wiring left: {hits}"
        shutil.copy(src, home / ".claude" / "skill-overrides" / src.name)
        skill = home / ".agents" / "skills" / name
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text(f"---\nname: {name}\ndescription: upstream\n---\nUpstream.\n", encoding="utf-8")

    first = run(home)
    for name in PSTACK:
        landed = (home / ".agents" / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        want = (OVERRIDES / f"{name}.SKILL.md").read_text(encoding="utf-8")
        assert strip_flag(landed) == strip_flag(want), f"{name}: override did not land"
        assert f"restored   .agents/skills: {name}" in first, f"{name}: restore not reported"

    # A blocked copy (part E's flag) is the override already: no rewrite, flag kept.
    arena = home / ".agents" / "skills" / "arena" / "SKILL.md"
    text = arena.read_text(encoding="utf-8")
    end = text.find("\n---", 3) + 1
    blocked = text[:end] + FLAG + text[end:]
    arena.write_text(blocked, encoding="utf-8")
    assert blocked.index(FLAG) < blocked.index("\n---", 3), "flag sits in the frontmatter"
    second = run(home)
    assert "restored" not in second, f"settled overrides were rewritten:\n{second}"
    assert arena.read_text(encoding="utf-8") == blocked, "the block flag was dropped"

    # comment-sicko ships beside the other agents for no-comments to spawn.
    agent = COMMENT_SICKO.read_text(encoding="utf-8")
    assert agent.startswith("---\nname: comment-sicko\n"), "comment-sicko frontmatter"
    print("ok")
finally:
    shutil.rmtree(tmp)
