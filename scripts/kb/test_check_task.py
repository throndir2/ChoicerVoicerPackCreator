"""Local checks for the task record used by coding agents."""

import unittest

from check_task import validate


class TaskRecordTests(unittest.TestCase):
    def setUp(self):
        self.task = {
            "goal": "Check a KB edit",
            "inputs": "A new guide",
            "output": "Indexed guide",
            "constraints": "No application changes",
            "done_when": {"links": "0 errors", "scope": "Docs only"},
        }

    def test_plan_requires_targets_but_not_evidence(self):
        validate(self.task, plan=True)
        with self.assertRaisesRegex(ValueError, "evidence"):
            validate(self.task)
        self.task["done_when"] = {}
        with self.assertRaisesRegex(ValueError, "done_when"):
            validate(self.task, plan=True)

    def test_every_target_needs_matching_local_proof(self):
        proof = {"links": {"command": "python scripts\\kb\\check_kb.py", "observed": "0 errors"}}
        self.task["evidence"] = proof
        with self.assertRaisesRegex(ValueError, "scope"):
            validate(self.task)
        proof["scope"] = {"command": "git diff --name-only", "observed": "Also code"}
        with self.assertRaisesRegex(ValueError, "scope"):
            validate(self.task)
        proof["scope"]["observed"] = "Docs only"
        validate(self.task)
        proof["links"]["command"] = " "
        with self.assertRaisesRegex(ValueError, "links"):
            validate(self.task)
