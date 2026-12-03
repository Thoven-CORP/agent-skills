#!/usr/bin/env python3
"""workflow-blocks.py: the When lines, the class questions and a Workflow's Blocks, run as a caller runs it."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "workflow-blocks.py"
REPO = HERE.parent
TABLE = """| Question | Answers | Effect |
| Kind | build, fix, docs | x |
| Surface | component, motion | x |
| Size | narrow, wide, large | x |
| Decision | settled, contested | x |
| Signal | frame, state | x |
"""


def run(*args, stdin="", blocks=None):
    env = dict(os.environ)
    if blocks is not None:
        env["BLOCKS"] = str(blocks)
    got = subprocess.run([sys.executable, str(SCRIPT), *args], input=stdin, capture_output=True, text=True, env=env)
    return got.returncode, got.stdout + got.stderr


def record(confidence, **answers):
    return json.dumps({"status": "answered", "answers": {
        k: {"value": v, "confidence": confidence, "binding": confidence >= 0.7} for k, v in answers.items()}})


class WorkflowBlocksTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())

    def blocks(self, body):
        path = self.dir / "workflow-blocks.md"
        path.write_text(TABLE + body)
        return path

    def workflow(self, text):
        path = self.dir / "workflow.md"
        path.write_text(text)
        return path

    def test_the_repo_blocks_schemas_and_ticket_example_pass(self):
        text = (REPO / "skills/dev/workspace/references/WORKFLOW.md").read_text()
        start = text.index("```\n## Workflow") + 4
        example = self.workflow(text[start:text.index("```", start)])
        code, out = run("check", "--schema", str(REPO / "evals/schemas/orchestrate-frontend.json"),
                        "--schema", str(REPO / "evals/schemas/orchestrate-backend.json"), str(example))
        self.assertEqual(0, code, out)

    def test_a_ticket_read_back_from_linear_passes_and_a_folded_copy_fails(self):
        readback = (HERE / "fixtures/thv-2385-readback.md").read_text()
        self.assertEqual(0, run("check", str(self.workflow(readback)))[0])
        folds = {
            "indented": readback.replace("\n\nChecks\n\n* ", "\n   Checks\n   * "),
            "no blank line": readback.replace("\n\nChecks\n\n", "\nChecks\n"),
        }
        for name, text in folds.items():
            with self.subTest(name):
                self.assertNotEqual(readback, text)
                code, out = run("check", str(self.workflow(text)))
                self.assertEqual(1, code, out)
                self.assertIn("Checks is folded into the list above it", out)

    def test_a_composed_component_and_motion_ticket_matches_both_blocks_and_ship(self):
        code, out = run("match", "build · component, motion · wide · settled")
        self.assertEqual((0, ["component-end-to-end", "motion-pass", "ship"]), (code, out.split()))

    def test_an_empty_or_tableless_blocks_file_is_refused(self):
        for body in ("", "### a\n- **When:** kind build.\n"):
            path = self.dir / "empty.md"
            path.write_text(body)
            self.assertEqual(2, run("check", blocks=path)[0])

    def test_a_when_term_the_questions_never_produce_is_a_finding(self):
        code, out = run("check", blocks=self.blocks(
            "### a\n- **When:** kind build · a frame exists.\n- **Runs:** builder.\n"
            "### b\n- **When:** kind fix, docs.\n- **Runs:** builder.\n"))
        self.assertEqual(1, code)
        self.assertIn("When names 'a'", out)
        self.assertIn("a: no classification reaches it", out)

    def test_a_kind_no_block_names_is_a_finding(self):
        code, out = run("check", blocks=self.blocks("### a\n- **When:** kind build, fix.\n- **Runs:** builder.\n"))
        self.assertEqual(1, code)
        self.assertIn("kind docs: no block's When line names it", out)

    def test_a_schema_must_ask_the_class_questions_with_the_table_answers(self):
        schema = self.dir / "s.json"
        schema.write_text(json.dumps({"questions": {"kind": {"criteria": {"build": "", "fix": ""}}}}))
        code, out = run("check", "--schema", str(schema))
        self.assertEqual(1, code)
        self.assertIn("question kind answers", out)
        self.assertIn("no yes-or-no question moves", out)

    def test_holds_counts_only_binding_answers(self):
        low = record(0.05, kind="fix", decision="settled")
        self.assertEqual(1, run("holds", "bug-fix", stdin=low)[0])
        self.assertEqual(0, run("holds", "bug-fix", stdin=record(0.9, kind="fix"))[0])
        self.assertEqual(2, run("holds", "bug-fix", stdin="")[0])

    def test_a_workflow_whose_blocks_or_modifiers_do_not_follow_its_class_is_refused(self):
        cases = {
            "Blocks is": "Class: build · component · narrow · settled\nBlocks: component-end-to-end\nSteps\n1. /building-components: done when x.\n",
            "size wide puts /architect first": "Class: fix · component · wide · settled\nBlocks: bug-fix + ship\nSteps\n1. /debug: done when x.\nMain steps\n1. /check-build: done when x.\n",
            "is a main step": "Class: fix · component · narrow · settled\nBlocks: bug-fix + ship\nSteps\n1. /debug: done when x.\n2. /publish: done when x.\nMain steps\n1. /check-build: done when x.\n",
            "under Main steps": "Class: fix · component · narrow · settled\nBlocks: bug-fix + ship\nSteps\n1. /debug: done when x.\n",
            "decision contested": "Class: fix · component · narrow · contested\nBlocks: bug-fix + ship\nSteps\n1. /debug: done when x.\nMain steps\n1. /check-build: done when x.\n",
        }
        for finding, text in cases.items():
            with self.subTest(finding):
                code, out = run("check", str(self.workflow(text)))
                self.assertEqual(1, code, out)
                self.assertIn(finding, out)


if __name__ == "__main__":
    unittest.main()
