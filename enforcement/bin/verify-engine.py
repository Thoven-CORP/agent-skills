#!/usr/bin/env python3
"""Run focused checks for changed agent-skills tooling and issue a local receipt."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time


def git(root: Path, *args: str) -> str:
    result = subprocess.run(["git", *args], cwd=root, capture_output=True, timeout=10)
    if result.returncode:
        raise RuntimeError(os.fsdecode(result.stderr).strip() or f"git {args[0]} failed")
    return os.fsdecode(result.stdout).removesuffix("\n")


def capture(root: Path, ref: str):
    base = git(root, "rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}")
    head = git(root, "rev-parse", "--verify", "HEAD")
    merge = git(root, "merge-base", base, head)
    paths = set(git(root, "diff", "--name-only", "--no-renames", "-z", merge, head, "--").split("\0")[:-1])
    status = git(root, "status", "--porcelain=v1", "--no-renames", "--untracked-files=all", "-z")
    staged, unstaged = set(), set()
    for entry in status.split("\0")[:-1]:
        if entry[0] not in " ?":
            staged.add(entry[3:])
        if entry[1] != " ":
            unstaged.add(entry[3:])
    overlap = staged & unstaged
    if overlap:
        raise RuntimeError(f"staged and working files differ: {sorted(overlap)}")

    # The index already records staged blobs and modes. Hash the actual files
    # too, including untracked inputs and symlink targets, without binary diffs.
    index = git(root, "ls-files", "--stage", "-z")
    digest = hashlib.sha256(os.fsencode(index))
    names = {entry.split("\t", 1)[1] for entry in index.split("\0")[:-1]}
    for name in sorted(names | unstaged):
        path = root / name
        digest.update(os.fsencode(name) + b"\0")
        if not path.exists() and not path.is_symlink():
            digest.update(b"deleted\0")
            continue
        digest.update(str(path.lstat().st_mode).encode() + b"\0")
        if path.is_symlink():
            if not path.resolve().is_relative_to(root):
                raise RuntimeError(f"external symlink requires review: {name}")
            digest.update(os.fsencode(os.readlink(path)) + b"\0")
        if path.is_file():
            digest.update(hashlib.sha256(path.read_bytes()).digest())
    identity = {"version": 1, "repo": str(root), "head": head, "base": base, "baseRef": ref,
                "mergeBase": merge, "fingerprint": digest.hexdigest()}
    return identity, checks_for(root, sorted(paths | staged | unstaged), merge)


def evidence_path(root: Path) -> Path:
    path = Path(git(root, "rev-parse", "--git-path", "thoven-verify.json"))
    return (root / path).resolve() if not path.is_absolute() else path


def write_receipt(path: Path, receipt: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix="thoven-verify-", dir=path.parent)
    try:
        with os.fdopen(fd, "w") as stream:
            json.dump(receipt, stream, sort_keys=True)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, path)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def check_evidence(root: Path, supplied: dict) -> int:
    try:
        stored = json.loads(evidence_path(root).read_text())
        identity, expected = capture(root, stored["baseRef"])
        rows = stored["rows"]
        valid = (stored == supplied and identity.items() <= stored.items()
                 and stored["status"] == "PASS" and bool(expected)
                 and isinstance(stored["seconds"], (int, float))
                 and isinstance(rows, list)
                 and [(r["id"], r["command"]) for r in rows] == expected
                 and all(r["status"] == "PASS" and isinstance(r["seconds"], (int, float)) for r in rows))
    except (OSError, ValueError, KeyError, TypeError, RuntimeError):
        valid = False
    if not valid:
        print("bin/verify: evidence is missing, stale, or mismatches required checks", file=sys.stderr)
    return 0 if valid else 1


def checks_for(root: Path, paths: list[str], merge: str) -> list[tuple[str, list[str]]]:
    if not paths:
        return []
    existing = [p for p in paths if (root / p).is_file()]
    checks: list[tuple[str, list[str]]] = [("diff-check", ["git", "diff", "--check", merge, "--"])]

    if any(p.startswith("herdr/plugins/thoven-workflow/verify/") and p.endswith(".py") for p in existing):
        checks.append(("done-verifier-tests", [sys.executable, "-m", "unittest", "discover", "-s", "herdr/plugins/thoven-workflow/verify", "-p", "test_*.py"]))
    for path in existing:
        with (root / path).open(errors="replace") as source:
            first = source.readline()
        interpreter = first if first.startswith("#!") else ""
        if path.endswith(".py") or "python3" in interpreter:
            checks.append((f"py-compile:{path}", [sys.executable, "-c", "import pathlib,sys; compile(pathlib.Path(sys.argv[1]).read_text(),sys.argv[1],'exec')", path]))
        if path.endswith(".sh") or ("sh" in interpreter and ("/bin/" in f"/{path}" or "/hooks/" in f"/{path}")):
            checks.append((f"shellcheck:{path}", ["shellcheck", path]))
    if any(path.endswith(("thoven-stale-refs", "thoven-stale-refs-test", "thoven-stale-ref-calls.py")) for path in paths):
        checks.append(("stale-refs-canaries", ["enforcement/bin/thoven-stale-refs-test"]))
    if any(path in ("bin/verify", "enforcement/bin/verify-engine.py", "enforcement/bin/test-verify.py") for path in paths):
        checks.append(("verify-receipt-canaries", [sys.executable, "enforcement/bin/test-verify.py"]))
    if any(path.endswith(("thoven-track-edits", "test-track-edits.py")) for path in paths):
        checks.append(("edit-tracker-canaries", [sys.executable, "enforcement/bin/test-track-edits.py"]))
    return checks


def terminate(child):
    try:
        os.killpg(child.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    try:
        child.wait(timeout=2)
    except subprocess.TimeoutExpired:
        os.killpg(child.pid, signal.SIGKILL)
        child.wait()
    try:
        os.killpg(child.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def execute(command, root):
    fd = os.environ.get("THOVEN_VERIFY_LOCK_FD")
    with tempfile.TemporaryFile(mode="w+") as output:
        child = subprocess.Popen(command, cwd=root, stdout=output, stderr=output,
                                 start_new_session=True, pass_fds=(int(fd),) if fd else ())
        try:
            code = child.wait(timeout=300)
        finally:
            terminate(child)
        output.seek(0)
        return code, output.read()


def verify(root: Path, base: str) -> int:
    started_all = time.monotonic()
    receipt_file = evidence_path(root)
    receipt_file.unlink(missing_ok=True)
    rows = []
    status = "BLOCKED"
    identity = {"version": 1, "repo": str(root), "head": None, "base": base, "baseRef": base,
                "mergeBase": None, "fingerprint": None}
    try:
        identity, plan = capture(root, base)
        if not plan:
            raise RuntimeError("no changed paths; no verification claim")
        for row_id, command in plan:
            started = time.monotonic()
            code, output = execute(command, root)
            rows.append({"id": row_id, "command": command, "status": "PASS" if code == 0 else "FAIL",
                         "seconds": round(time.monotonic() - started, 3)})
            if code:
                print(f"FAIL {row_id} (exit {code})\n{output}", file=sys.stderr)
        if capture(root, base) != (identity, plan):
            raise RuntimeError("repository changed during verification")
        status = "PASS" if all(row["status"] == "PASS" for row in rows) else "FAIL"
    except (OSError, RuntimeError, subprocess.TimeoutExpired, KeyboardInterrupt) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
    receipt = {**identity, "seconds": round(time.monotonic() - started_all, 3), "status": status, "rows": rows}
    if status == "PASS":
        write_receipt(receipt_file, receipt)
    print("THOVEN_VERIFY_BEGIN")
    print(json.dumps(receipt, separators=(",", ":"), sort_keys=True))
    print("THOVEN_VERIFY_END")
    return 0 if status == "PASS" else 1 if status == "FAIL" else 2


def interrupted(_signal, _frame):
    raise KeyboardInterrupt


def main() -> int:
    signal.signal(signal.SIGTERM, interrupted)
    root = Path(git(Path.cwd(), "rev-parse", "--show-toplevel")).resolve()
    if len(sys.argv) == 2 and sys.argv[1] == "--check-evidence":
        try:
            supplied = json.load(sys.stdin)
        except json.JSONDecodeError:
            print("bin/verify: evidence input is not JSON", file=sys.stderr)
            return 2
        if not isinstance(supplied, dict):
            return 2
        return check_evidence(root, supplied)
    if len(sys.argv) != 1 and (len(sys.argv) != 3 or sys.argv[1] != "--base"):
        print("usage: bin/verify [--base <ref>] | bin/verify --check-evidence", file=sys.stderr)
        return 2
    base = sys.argv[2] if len(sys.argv) == 3 else os.environ.get("THOVEN_VERIFY_BASE", "origin/main")
    return verify(root, base)


if __name__ == "__main__":
    raise SystemExit(main())
