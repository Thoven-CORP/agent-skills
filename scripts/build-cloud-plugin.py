#!/usr/bin/env python3
"""Build the uploadable cloud plugins: Andres's core workflow plus each department.

Cloud sessions (claude.ai/code, project chats and threads) load skills only from plugins on
the claude.ai account, and the Thoven plugins there are zips uploaded to the Organization
library. This script builds those zips from one source each, so the cloud cannot drift from
the laptop:

- The core list is enforcement/config/skills-invocable.txt, the same list that decides which
  skills the model may call on the laptop.
- A Thoven skill is copied from skills/ in this repo. A third-party skill is fetched from its
  upstream repo at build time, never committed here (AGENTS.md), found by folder name in the
  repos listed under SOURCES.
- Thoven's changes to third-party skills are applied the way a laptop gets them:
  enforcement/hooks/reapply-skill-patches.py runs over a scratch HOME holding the copies and
  enforcement/skill-overrides/.
- Each department in plugins/departments.json is its own zip. `thoven-workflow` holds every
  core skill no department holds, so each skill has one home in the cloud.

    scripts/build-cloud-plugin.py [--out DIR]    build every zip into DIR (default /tmp/thoven-cloud-plugins)
    scripts/build-cloud-plugin.py --list         print what each plugin would hold, fetch nothing

Exits 1 when a core skill resolves nowhere, or `claude plugin validate` fails a plugin.
"""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INVOCABLE = ROOT / "enforcement" / "config" / "skills-invocable.txt"
INVENTORY = ROOT / "skills" / "dev" / "workspace" / "references" / "development-environment.json"
DEPARTMENTS = ROOT / "plugins" / "departments.json"
OVERRIDES = ROOT / "enforcement" / "skill-overrides"
PATCHER = ROOT / "enforcement" / "hooks" / "reapply-skill-patches.py"
WORKFLOW = "thoven-workflow"

# Upstream repos searched, in order, for a core skill this repo does not hold. A name found in
# two repos takes the first. Add a repo here when skills-invocable.txt names a skill from it.
SOURCES = [
    "cursor/plugins",
    "mattpocock/skills",
    "emilkowalski/skills",
    "jakubkrehel/skills",
    "t3dotgg/tstack",
    "vercel/components.build",
    "vercel-labs/agent-skills",
    "vercel-labs/agent-browser",
    "jakubantalik/transitions-dev",
]
# Core names that are not skill folders anywhere, with the reason they stay out.
NOT_A_SKILL = {"rex": "Rex's CLI installs its own stub on the laptop; it has no skill folder upstream."}


def fail(msg):
    print(f"build-cloud-plugin: {msg}", file=sys.stderr)
    sys.exit(1)


def core_names():
    names = sorted({l.strip() for l in INVOCABLE.read_text().splitlines() if l.strip() and not l.lstrip().startswith("#")})
    if not names:
        fail(f"{INVOCABLE} lists no skills")
    return names


def thoven_skills():
    found = {}
    for p in sorted((ROOT / "skills").rglob("SKILL.md")):
        found.setdefault(p.parent.name, p.parent)
    return found


def departments():
    cfg = json.loads(DEPARTMENTS.read_text())
    return {d["name"]: [Path(s).name for s in d["skills"]] for d in cfg["departments"]}


def clone(repo, into):
    dest = into / repo.replace("/", "__")
    if not dest.exists():
        subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{repo}.git", str(dest)], check=True)
    sha = subprocess.run(["git", "-C", str(dest), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    return dest, sha


def skill_name(skill_md):
    m = re.search(r"^name:\s*['\"]?([^'\"\n]+)", skill_md.read_text(errors="replace").split("\n---", 1)[0], re.M)
    return m.group(1).strip() if m else skill_md.parent.name


def inventory_paths():
    """The laptop's recorded source and path for each third-party skill: the same copy the laptop runs."""
    inv = json.loads(INVENTORY.read_text())
    return {s["name"]: (g["source"], Path(s["skillPath"]).parent)
            for g in inv["globalLockedSkills"] for s in g.get("skills", []) if s.get("skillPath")}


def find_upstream(name, clones, known):
    if name in known and known[name][0] in clones:
        repo, rel = known[name]
        path = clones[repo][0] / rel
        if (path / "SKILL.md").is_file():
            return repo, path
    # Match the folder name or the frontmatter name: vercel-react-best-practices lives in react-best-practices/.
    for repo, (dest, _) in clones.items():
        hits = sorted(p.parent for p in dest.rglob("SKILL.md")
                      if ".git" not in p.parts and name in (p.parent.name, skill_name(p)))
        if hits:
            # Prefer a Claude Code harness copy, then the shortest path.
            hits.sort(key=lambda p: ("claude-code" not in p.parts, len(p.parts)))
            return repo, hits[0]
    return None, None


def license_for(skill_dir, repo_root):
    for d in [skill_dir, *skill_dir.parents]:
        for f in sorted(d.glob("LICENSE*")):
            return f
        if d == repo_root:
            break
    return None


def plan(names, thoven, depts):
    in_dept = {s for skills in depts.values() for s in skills}
    workflow = [n for n in names if n not in in_dept and n not in NOT_A_SKILL]
    return {**depts, WORKFLOW: workflow}


def write_manifest(plugin_dir, name, description):
    (plugin_dir / ".claude-plugin").mkdir(parents=True, exist_ok=True)
    manifest = {"name": name, "description": description, "author": {"name": "Thoven"}}
    (plugin_dir / ".claude-plugin" / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n")


def main():
    args = sys.argv[1:]
    out = Path(args[args.index("--out") + 1]) if "--out" in args else Path("/tmp/thoven-cloud-plugins")
    names, thoven, depts = core_names(), thoven_skills(), departments()
    plugins = plan(names, thoven, depts)
    if "--list" in args:
        for p, skills in plugins.items():
            print(f"{p} ({len(skills)}): {' '.join(skills)}")
        for n, why in NOT_A_SKILL.items():
            print(f"left out: {n}: {why}")
        return

    work = Path(tempfile.mkdtemp(prefix="cloud-plugin."))
    home = work / "home"
    agents = home / ".agents" / "skills"
    agents.mkdir(parents=True)
    (home / ".claude").mkdir()
    clones, origin, licenses, known = {}, {}, {}, inventory_paths()
    wanted = sorted({s for skills in plugins.values() for s in skills})
    for n in wanted:
        if n in thoven:
            shutil.copytree(thoven[n], agents / n, symlinks=False)
            origin[n] = "Thoven-CORP/agent-skills"
            continue
        if not clones:
            for repo in SOURCES:
                clones[repo] = clone(repo, work / "src")
        repo, path = find_upstream(n, clones, known)
        if not repo:
            fail(f"core skill {n} is in neither skills/ nor any SOURCES repo; add its repo to SOURCES")
        shutil.copytree(path, agents / n, symlinks=False)
        origin[n] = repo
        lic = license_for(path, clones[repo][0])
        if lic:
            licenses[repo + ":" + str(lic.parent.relative_to(clones[repo][0]))] = lic

    # Thoven's overrides and patch table, applied as on the laptop.
    shutil.copytree(OVERRIDES, home / ".claude" / "skill-overrides")
    shutil.copy(INVOCABLE, home / ".claude" / "skills-invocable.txt")
    subprocess.run([sys.executable, "-I", str(PATCHER)], env={**os.environ, "HOME": str(home)}, check=True, capture_output=True)

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    descriptions = {d["name"]: d["description"] for d in json.loads(DEPARTMENTS.read_text())["departments"]}
    descriptions[WORKFLOW] = ("Andres's core engineering workflow for cloud sessions: session style, dispatch, orchestration, "
                              "planning, building, checks, review and shipping. Generated by agent-skills "
                              "scripts/build-cloud-plugin.py from enforcement/config/skills-invocable.txt.")
    for p, skills in plugins.items():
        pdir = out / p
        write_manifest(pdir, p, descriptions[p])
        for s in skills:
            shutil.copytree(agents / s, pdir / "skills" / s, symlinks=False)
        lines = [f"{p}: built by agent-skills scripts/build-cloud-plugin.py", ""]
        for s in skills:
            repo = origin[s]
            sha = clones[repo][1] if repo in clones else subprocess.run(
                ["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
            lines.append(f"{s}: {repo} @ {sha}")
        (pdir / "NOTICE").write_text("\n".join(lines) + "\n")
        for key, lic in licenses.items():
            if any(origin[s] == key.split(":")[0] for s in skills):
                (pdir / "licenses").mkdir(exist_ok=True)
                shutil.copy(lic, pdir / "licenses" / (re.sub(r"[^A-Za-z0-9.-]+", "_", key) + ".txt"))
        res = subprocess.run(["claude", "plugin", "validate", str(pdir)], capture_output=True, text=True)
        if res.returncode != 0:
            fail(f"{p} failed validation:\n{res.stdout}{res.stderr}")
        shutil.make_archive(str(out / p), "zip", out, p)
        print(f"{p}: {len(skills)} skills -> {out / (p + '.zip')}")
    shutil.rmtree(work)


main()
