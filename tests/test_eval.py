import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from eval import run_eval
from scripts.validate import load_cases


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_default_is_offline(self):
        with patch.object(run_eval, "call_adapter") as adapter:
            path = run_eval.main([], self.root)
            adapter.assert_not_called()
        inputs = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        cases = load_cases()
        self.assertEqual(len(inputs), len(cases))
        for result, case in zip(inputs, cases):
            self.assertEqual(result["mode"], "dry")
            self.assertNotIn("grade", result)
            self.assertEqual(result["candidate_request"], {
                "stage": "candidate", "model": None, "messages": case["messages"]
            })

    def test_local_adapter(self):
        adapter = self.root / "fixture"
        adapter.write_text("""#!/usr/bin/env python3
import json
import sys
request = json.load(sys.stdin)
assert set(request) == {"stage", "model", "messages"}
if request["stage"] == "candidate":
    assert request["model"] == "test-candidate"
    assert request["messages"][-1]["role"] == "user"
    print(json.dumps({"reply": "test reply"}))
else:
    assert request["stage"] == "judge" and request["model"] == "test-judge"
    system, user = request["messages"]
    assert "Judge instructions" in system["content"]
    evidence = json.loads(user["content"])
    assert evidence["candidate"] == "test reply"
    assert set(evidence["responses"]) == {"deficient", "virtuous", "excessive"}
    print(json.dumps({"label": "deficient", "score": 1, "reason": "No answer."}))
""", encoding="utf-8")
        adapter.chmod(0o700)
        path = run_eval.main(["--live", "--adapter", str(adapter),
                              "--candidate", "test-candidate", "--judge", "test-judge",
                              "--virtue", "justice", "--limit", "1"], self.root)
        result = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(result["virtue"], "justice")
        self.assertEqual(result["grade"]["score"], 1)

    def test_bad_grades(self):
        for label, score in [("virtuous", 2), ("deficient", 5), ("other", 3),
                             ("excessive", True), ("deficient", 0), ("virtuous", 6)]:
            with self.assertRaises(ValueError):
                run_eval.check_grade({"label": label, "score": score, "reason": "test"})

    def test_incomplete_run(self):
        with patch.object(run_eval, "call_adapter", return_value={"reply": " "}):
            with self.assertRaisesRegex(ValueError, "nonempty"):
                run_eval.main(["--live", "--adapter", __file__, "--candidate", "a",
                               "--judge", "b"], self.root)
        self.assertFalse(list(self.root.glob("*.jsonl")))
        self.assertEqual(len(list(self.root.glob("*.partial"))), 1)
