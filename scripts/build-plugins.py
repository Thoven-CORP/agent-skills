#!/usr/bin/env python3
"""Build the Claude Code plugin marketplace from plugins/departments.json.

departments.json is the only list of which skill sits in which department. This script
writes plugins/<dept>/.claude-plugin/plugin.json, symlinks each skill into
plugins/<dept>/skills/, and writes .claude-plugin/marketplace.json. Skills stay in skills/;
Claude Code follows the symlinks when it copies a plugin into its cache.

    scripts/build-plugins.py           write everything
    scripts/build-plugins.py --check   exit 1 if what is on disk differs from what would be written

"upstream" entries are third-party plugins that stay in their own repo. They are listed in the
marketplace with a github source, so installs follow the upstream repo and nothing is copied here.

plugin.json carries no version on purpose: Claude Code then uses the git commit as the version,
so every push reaches installed users on the next `/plugin marketplace update`.

Refuses an empty department list, an unknown skill, a skill listed in two departments and an
upstream entry without a name or an owner/repo.
"""
import json, os, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = Path(os.environ.get("PLUGINS_CONFIG", ROOT / "plugins" / "departments.json"))


def fail(msg):
    print(f"build-plugins: {msg}", file=sys.stderr)
    sys.exit(1)


def load():
    cfg = json.loads(CONFIG.read_text())
    depts = cfg.get("departments", [])
    if not depts:
        fail(f"{CONFIG} lists no departments")
    seen = {}
    for d in depts:
        if not d.get("skills"):
            fail(f"department {d.get('name')} lists no skills")
        for s in d["skills"]:
            if not (ROOT / "skills" / s / "SKILL.md").is_file():
                fail(f"{d['name']}: skills/{s}/SKILL.md does not exist")
            if s in seen:
                fail(f"skills/{s} is in both {seen[s]} and {d['name']}")
            seen[s] = d["name"]
    for u in cfg.get("upstream", []):
        if not u.get("name") or u.get("repo", "").count("/") != 1:
            fail(f"upstream entry needs a name and an owner/repo: {u}")
    return cfg


def render(cfg):
    """Return {path: content-or-symlink-target} for every file the build owns."""
    out = {}
    plugins = []
    for d in cfg["departments"]:
        base = ROOT / "plugins" / d["name"]
        manifest = {"name": d["name"], "description": d["description"],
                    "author": cfg["marketplace"]["owner"]}
        out[base / ".claude-plugin" / "plugin.json"] = json.dumps(manifest, indent=2) + "\n"
        for s in d["skills"]:
            link = base / "skills" / Path(s).name
            if link in out:
                fail(f"{d['name']}: two skills are named {Path(s).name}")
            out[link] = ("symlink", os.path.relpath(ROOT / "skills" / s, link.parent))
        plugins.append({"name": d["name"], "source": f"./plugins/{d['name']}", "description": d["description"]})
    for u in cfg.get("upstream", []):
        plugins.append({"name": u["name"], "source": {"source": "github", "repo": u["repo"]}, "description": u["description"]})
    market = {**cfg["marketplace"], "plugins": plugins}
    out[ROOT / ".claude-plugin" / "marketplace.json"] = json.dumps(market, indent=2) + "\n"
    return out


def on_disk(path, want):
    if isinstance(want, tuple):
        return path.is_symlink() and os.readlink(path) == want[1]
    return path.is_file() and not path.is_symlink() and path.read_text() == want


def stale(cfg, want):
    names = {d["name"] for d in cfg["departments"]}
    plugins = ROOT / "plugins"
    found = [p for p in plugins.iterdir() if p.is_dir() and p.name not in names] if plugins.is_dir() else []
    for n in names:
        sk = plugins / n / "skills"
        if sk.is_dir():
            found += [p for p in sk.iterdir() if p not in want]
    return found


def main():
    check = "--check" in sys.argv
    cfg = load()
    want = render(cfg)
    extra = stale(cfg, want)
    if check:
        bad = [str(p.relative_to(ROOT)) for p, w in want.items() if not on_disk(p, w)]
        bad += [str(p.relative_to(ROOT)) + " (not in departments.json)" for p in extra]
        if bad:
            fail("out of date, run scripts/build-plugins.py:\n  " + "\n  ".join(bad))
        print(f"build-plugins: {len(cfg['departments'])} departments, {sum(1 for w in want.values() if isinstance(w, tuple))} skills, up to date")
        return
    for p in extra:
        shutil.rmtree(p) if p.is_dir() and not p.is_symlink() else p.unlink()
    for p, w in want.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        if on_disk(p, w):
            continue
        if p.is_symlink() or p.exists():
            p.unlink()
        if isinstance(w, tuple):
            os.symlink(w[1], p)
        else:
            p.write_text(w)
    print(f"build-plugins: wrote {len(cfg['departments'])} departments")


main()
