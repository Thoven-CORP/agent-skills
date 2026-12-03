#!/usr/bin/env python3
"""Reads orchestrate's workflow-blocks.md as data: the Classify table's answers and each block's
When and Runs lines. A When line is clauses joined by " · ", each a question and the answers that
satisfy it ("kind build · surface component, screen · decision settled"); a question it leaves out
takes any answer. A Class line answers the five questions in the table's order, with the surfaces
and signals as lists ("build · component, motion · wide · settled · state").

    workflow-blocks.py match "<Class line>"        the blocks that hold, one per line
    workflow-blocks.py holds <block> < record.json  exit 0 when the block holds on the binding
                                                    answers of a classify record alone
    workflow-blocks.py check [--schema S.json]... [WORKFLOW.md]...
        every When answer is a table answer, every block holds for some classification, every
        kind matches a block, each schema asks the class questions with the table's answers, and
        each Workflow's Blocks line is what its Class line matches, with its modifiers' steps.
        A WORKFLOW.md may be a whole ticket as read back from Linear: only its ## Workflow section
        is read, and a Checks, Main steps or Moments line that Linear folded into the list above
        it (indented, or with no blank line before it) is a finding

BLOCKS overrides the blocks file. Exit 1 on a finding, 2 on unreadable input.
"""
import itertools
import json
import os
import re
import sys
from pathlib import Path

BLOCKS = Path(os.environ.get("BLOCKS") or
              Path(__file__).resolve().parent.parent / "skills/dev/orchestrate/references/workflow-blocks.md")
QUESTIONS = ("kind", "surface", "size", "decision", "signal")
LISTS = ("surface", "signal")
NOULS = {"moves": ("surface", "motion"), "frame": ("signal", "frame"), "state": ("signal", "state"),
         "risk": ("signal", "risk")}
SEP = re.compile(r"\s*,\s*|\s+or\s+")


def die(message):
    print(message, file=sys.stderr)
    sys.exit(2)


def load(path=BLOCKS):
    """(answers per question, {block: (When clauses, runs)}) from the blocks file."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        die(f"no blocks file at {path}")
    answers, blocks, name = {}, {}, None
    for line in text.splitlines():
        row = re.match(r"^\|\s*(Kind|Surface|Size|Decision|Signal)\s*\|([^|]*)\|", line)
        if row:
            answers[row.group(1).lower()] = [a for a in SEP.split(row.group(2).strip()) if a]
        head = re.match(r"^###\s+(\S+)", line)
        if head:
            name = head.group(1)
            blocks[name] = [{}, None]
        when = re.match(r"^- \*\*When:\*\*\s*(.*?)\.?\s*$", line)
        if when and name:
            for clause in when.group(1).split(" · "):
                question, _, rest = clause.strip().partition(" ")
                blocks[name][0][question] = [a for a in SEP.split(rest.strip()) if a]
        runs = re.match(r"^- \*\*Runs:\*\*\s*(\w+)", line)
        if runs and name:
            blocks[name][1] = runs.group(1)
    if set(answers) != set(QUESTIONS) or not blocks:
        die(f"{path}: the Classify table needs rows {', '.join(QUESTIONS)}, and the file needs ### blocks")
    return answers, {k: tuple(v) for k, v in blocks.items()}


def parse_class(line):
    fields = [f.strip() for f in re.sub(r"^\s*Class:\s*", "", line).split(" · ")]
    if len(fields) not in (4, 5):
        die(f"a Class line has four or five fields joined by ' · ': {line!r}")
    fields += [""] * (5 - len(fields))
    return {q: ([a for a in SEP.split(f) if a] if q in LISTS else f) for q, f in zip(QUESTIONS, fields)}


def holds(when, cls):
    for question, wanted in when.items():
        got = cls.get(question)
        got = got if isinstance(got, list) else [got] if got else []
        if not set(got) & set(wanted):
            return False
    return True


def match(blocks, cls):
    return [name for name, (when, _) in blocks.items() if holds(when, cls)]


def from_record(record):
    """The binding answers of a classify record as a partial class."""
    cls = {}
    if record.get("status") != "answered":
        return cls
    for key, answer in record.get("answers", {}).items():
        if not answer.get("binding"):
            continue
        if key in ("kind", "surface", "size", "decision"):
            cls.setdefault(key, [] if key in LISTS else answer["value"])
            if key in LISTS:
                cls[key].append(answer["value"])
        elif key in NOULS and answer.get("value") is True:
            question, value = NOULS[key]
            cls.setdefault(question, []).append(value)
    return cls


def check(answers, blocks, schemas, workflows):
    problems = []
    for name, (when, runs) in blocks.items():
        if runs not in ("builder", "main"):
            problems.append(f"{name}: Runs is builder or main, not {runs!r}")
        for question, wanted in when.items():
            if question not in answers:
                problems.append(f"{name}: When names {question!r}, which is not a Classify question")
                continue
            for answer in set(wanted) - set(answers[question]):
                problems.append(f"{name}: When answer {question} {answer!r} is not in the Classify table")
    reached = set()
    for kind, surface, size, decision in itertools.product(*(answers[q] for q in QUESTIONS[:4])):
        for signal in [[]] + [[s] for s in answers["signal"]]:
            reached |= set(match(blocks, {"kind": kind, "surface": [surface], "size": size,
                                          "decision": decision, "signal": signal}))
    named = {k for when, _ in blocks.values() for k in when.get("kind", [])}
    problems += [f"{b}: no classification reaches it" for b in blocks if b not in reached]
    problems += [f"kind {k}: no block's When line names it" for k in answers["kind"] if k not in named]
    for path in schemas:
        try:
            questions = json.loads(Path(path).read_text())["questions"]
        except (OSError, ValueError, KeyError):
            die(f"{path}: not a schema with questions")
        for q in ("kind", "surface", "size", "decision"):
            keys = sorted((questions.get(q) or {}).get("criteria") or {})
            if keys != sorted(answers[q]):
                problems.append(f"{Path(path).name}: question {q} answers {keys}, the table {sorted(answers[q])}")
        for q in NOULS:
            if (questions.get(q) or {}).get("type") != "noul":
                problems.append(f"{Path(path).name}: no yes-or-no question {q}")
    for path in workflows:
        problems += check_workflow(answers, blocks, Path(path))
    return problems


def workflow_section(text):
    head = re.search(r"^## Workflow\s*$", text, re.M)
    if not head:
        return text
    rest = text[head.end():]
    end = re.search(r"^## ", rest, re.M)
    return rest[:end.start()] if end else rest


def folded(path, text):
    """Linear reflows a label written right under a list into that list's last item (THV-2385)."""
    problems, lines = [], text.splitlines()
    for i, line in enumerate(lines):
        label = re.match(r"^(\s*)(Checks|Main steps|Moments:)", line)
        if not label:
            continue
        above = lines[i - 1] if i else ""
        if label.group(1) or re.match(r"^\s*(\d+[.)]|[-*])\s", above):
            problems.append(f"{path.name}: {label.group(2).rstrip(':')} is folded into the list above it; "
                            "start it at column 0 after a blank line")
    if re.search(r"^Steps\s*$", text, re.M) and not re.search(r"^Checks\s*$", text, re.M):
        problems.append(f"{path.name}: no Checks line at column 0")
    return problems


def check_workflow(answers, blocks, path):
    text = workflow_section(path.read_text(encoding="utf-8"))
    class_line = re.search(r"^Class:.*$", text, re.M)
    blocks_line = re.search(r"^Blocks:\s*(.*)$", text, re.M)
    if not class_line or not blocks_line:
        return [f"{path.name}: no Class or Blocks line"]
    cls = parse_class(class_line.group(0))
    problems = folded(path, text)
    for q in QUESTIONS:
        for answer in (cls[q] if q in LISTS else [cls[q]]):
            if answer not in answers[q]:
                problems.append(f"{path.name}: Class {q} {answer!r} is not in the Classify table")
    want = match(blocks, cls)
    got = [b.strip() for b in blocks_line.group(1).split("+") if b.strip()]
    if sorted(got) != sorted(want):
        problems.append(f"{path.name}: Blocks is {' + '.join(got)}, the Class line matches {' + '.join(want)}")
    steps, main, part = [], [], None
    for line in text.splitlines():
        if re.match(r"^\s*Main steps\s*$", line):
            part = main
        elif re.match(r"^\s*Steps\s*$", line):
            part = steps
        elif re.match(r"^\s*(Moments|Checks|Principles|Class|Blocks|```)", line):
            part = None
        step = re.match(r"^\s*\d+[.)]\s*(?:/([a-z][a-z0-9-]*))?", line)
        if step and part is not None:
            part.append(step.group(1))
    leads = [s for s in steps if s]
    if cls["size"] == "wide" and (not steps or steps[0] != "architect"):
        problems.append(f"{path.name}: size wide puts /architect first in Steps")
    if cls["size"] == "large":
        problems.append(f"{path.name}: size large is split into units, each with its own Workflow")
    if cls["decision"] == "contested" and "interrogate" not in leads:
        problems.append(f"{path.name}: decision contested puts /interrogate in Steps")
    if cls["decision"] == "open paths" and not {"prototype", "variant"} & set(leads):
        problems.append(f"{path.name}: decision open paths puts /prototype or /variant in Steps")
    builder = {s for b, (_, runs) in blocks.items() if runs == "builder" for s in block_skills(b)}
    for s in leads:
        if s not in builder and s in {s for b, (_, r) in blocks.items() if r == "main" for s in block_skills(b)}:
            problems.append(f"{path.name}: /{s} is a main step, so it goes under Main steps")
    if any(blocks[b][1] == "main" for b in want) and not main:
        problems.append(f"{path.name}: a block that Runs main has its steps under Main steps")
    return problems


def block_skills(name, _cache={}):
    if not _cache:
        current = None
        for line in BLOCKS.read_text(encoding="utf-8").splitlines():
            head = re.match(r"^###\s+(\S+)", line)
            current = head.group(1) if head else (None if line.startswith("## ") else current)
            lead = re.match(r"^\d+\.\s*/([a-z][a-z0-9-]*)", line)
            if current and lead:
                _cache.setdefault(current, set()).add(lead.group(1))
    return _cache.get(name, set())


def main(argv):
    if len(argv) < 2 or argv[1] not in ("match", "holds", "check"):
        die(__doc__)
    answers, blocks = load()
    if argv[1] == "match":
        if len(argv) != 3:
            die("match takes one Class line")
        print("\n".join(match(blocks, parse_class(argv[2]))))
        return 0
    if argv[1] == "holds":
        if len(argv) != 3 or argv[2] not in blocks:
            die(f"holds takes one block name: {', '.join(blocks)}")
        raw = sys.stdin.read()
        if not raw.strip():
            die("holds reads a classify record on stdin, and stdin is empty")
        cls = from_record(json.loads(raw))
        when = blocks[argv[2]][0]
        missing = [q for q in when if q not in ("surface", "signal") and q not in cls]
        ok = not missing and holds(when, cls)
        print(f"{argv[2]}: {'holds' if ok else 'does not hold'} on binding answers {json.dumps(cls)}")
        return 0 if ok else 1
    schemas, workflows, args = [], [], argv[2:]
    while args:
        if args[0] == "--schema" and len(args) > 1:
            schemas.append(args[1])
            args = args[2:]
        else:
            workflows.append(args.pop(0))
    problems = check(answers, blocks, schemas, workflows)
    for p in problems:
        print(f"FAIL  {p}")
    print(f"{len(blocks)} blocks, {len(answers['kind'])} kinds, {len(schemas)} schemas, {len(workflows)} workflows: "
          + ("every block reachable and every Workflow matches" if not problems else f"{len(problems)} problems"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
