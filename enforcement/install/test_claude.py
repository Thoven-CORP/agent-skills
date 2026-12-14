#!/usr/bin/env python3
"""Runs claude.py against a throwaway HOME under /tmp; never touches the real ~/.claude."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "claude.py"
KEY = "CLAUDE_CODE_PLUGIN_DIRS"

tmp = Path(tempfile.mkdtemp(prefix="thv1063.", dir="/tmp"))
stale = str(tmp / "thoven" / "agent-skills" / "claude" / "plugins" / "retired-plugin")
stale_worktree = str(tmp / "thoven" / "agent-skills-thv-1063" / "claude" / "plugins" / "retired-plugin")
settings = tmp / ".claude" / "settings.json"


def run(*args, ok=True):
    got = subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, env=dict(os.environ, HOME=str(tmp)))
    assert (got.returncode == 0) == ok, f"exit {got.returncode}\n{got.stdout}\n{got.stderr}"
    return got.stdout


def data():
    return json.loads(settings.read_text())


def write(value):
    settings.parent.mkdir(parents=True, exist_ok=True)
    settings.write_text(json.dumps(value, indent=2) + "\n")


try:
    # Empty input: no settings.json. Nothing is added to the env, and --apply leaves no env block.
    out = run()
    assert f"- env {KEY}: no stale entry" in out, out
    assert not settings.exists(), "dry run wrote settings.json"
    run("--apply")
    assert "env" not in data(), data()
    assert "hooks" in data(), "the hooks were not installed"
    out = run("--apply")
    assert "No changes." in out, out

    # Present input: the retired plugin folder, from the main checkout and a worktree, beside a live one.
    write({**data(), "env": {"OTHER": "1", KEY: f"{stale}:/opt/other-plugin:{stale_worktree}"}})
    original = settings.read_bytes()
    out = run()
    assert f"- env {KEY}: remove {stale}, {stale_worktree}" in out, out
    assert settings.read_bytes() == original, "dry run wrote settings.json"
    run("--apply")
    assert data()["env"] == {"OTHER": "1", KEY: "/opt/other-plugin"}, data()["env"]
    applied = settings.read_bytes()
    out = run("--apply")
    assert settings.read_bytes() == applied and "No changes." in out, out
    assert f"- env {KEY}: no stale entry" in out, out

    # When the stale folder was the only entry, the variable goes, and an env block left empty goes too.
    write({**data(), "env": {KEY: stale}})
    run("--apply")
    assert "env" not in data(), data()
    assert "--rollback" not in run("--help")

    # The session-procs hooks land on their three events with their modes.
    write({})
    run("--apply")
    for event, suffix in (("PostToolUse", "thoven-session-procs record"), ("SessionEnd", "thoven-session-procs end"),
                          ("SubagentStop", "thoven-session-procs end --agent")):
        found = [h["command"] for e in data()["hooks"][event] for h in e["hooks"] if "thoven-session-procs" in h["command"]]
        assert len(found) == 1 and found[0].endswith(suffix), (event, found)

    # The document size counter lands before and after each Linear whole-body save, and nowhere else.
    for event in ("PreToolUse", "PostToolUse"):
        found = [e.get("matcher") for e in data()["hooks"][event] for h in e["hooks"] if h["command"].endswith("/thoven-doc-size")]
        assert len(found) == 1, (event, found)
        for name in ("mcp__linear__save_document", "mcp__claude_ai_Linear__save_issue", "mcp__plugin_linear_linear__save_document"):
            assert re.search(found[0], name), (event, name)
        for name in ("mcp__linear__save_comment", "mcp__github__save_document", "mcp__linear__get_document"):
            assert not re.search(found[0], name), (event, name)
    assert (tmp / ".claude" / "hooks" / "thoven-doc-size").stat().st_mode & 0o111, "thoven-doc-size is not executable"

    # An installed doc-size hook under the old matcher is updated in place, once per event, and a second apply is a no-op.
    old_matcher = "^mcp__plugin_linear_linear__save_(document|issue)$"
    doc_cmd = f"{tmp / '.claude' / 'hooks'}/thoven-doc-size"
    write({"hooks": {event: [{"matcher": old_matcher, "hooks": [{"type": "command", "command": doc_cmd, "timeout": 5}]}]
                     for event in ("PreToolUse", "PostToolUse")}})
    out = run()
    assert "settings_entry[PreToolUse/^mcp__.*[Ll]inear.*__save_(document|issue)$]=update" in out, out
    run("--apply")
    for event in ("PreToolUse", "PostToolUse"):
        blocks = [e for e in data()["hooks"][event] if any(h["command"] == doc_cmd for h in e["hooks"])]
        assert len(blocks) == 1, (event, blocks)
        assert blocks[0]["matcher"] == "^mcp__.*[Ll]inear.*__save_(document|issue)$", blocks
        assert blocks[0]["hooks"][0]["timeout"] == 10, blocks
        assert re.search(blocks[0]["matcher"], "mcp__claude_ai_Linear__save_document")
    upgraded = settings.read_bytes()
    out = run("--apply")
    assert settings.read_bytes() == upgraded and "No changes." in out, out

    # A retired hook already installed is stripped; a live hook in the same block and on the same event stays.
    hooks_dir = tmp / ".claude" / "hooks"
    write({"hooks": {"Stop": [{"hooks": [{"type": "command", "command": f"{hooks_dir}/thoven-uncommitted", "timeout": 10}]},
                              {"hooks": [{"type": "command", "command": "/opt/notify", "timeout": 5},
                                         {"type": "command", "command": f"{hooks_dir}/thoven-uncommitted --dialect claude"}]}]}})
    out = run()
    assert out.count("- retired hook: remove Stop:") == 2, out
    run("--apply")
    assert data()["hooks"]["Stop"] == [{"hooks": [{"type": "command", "command": "/opt/notify", "timeout": 5}]}], data()["hooks"]["Stop"]
    assert "retired hook" not in run("--apply")
finally:
    assert tmp.name.startswith("thv1063.") and str(tmp.parent) == "/tmp", tmp
    shutil.rmtree(tmp)

print("test_claude: all passed")
