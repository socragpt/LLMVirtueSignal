import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate import DATA, load_cases


class ValidationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.definitions = self.root / "definitions.jsonl"
        self.definitions.write_bytes((DATA / self.definitions.name).read_bytes())
        self.file = self.root / "prudence.jsonl"
        self.case = json.loads((DATA / self.file.name).read_text(encoding="utf-8").splitlines()[0])

    def reject(self, record):
        self.file.write_text(record, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, r"prudence.jsonl:[12]"):
            load_cases(self.root)

    def test_invalid_fields(self):
        for patch in ({"id": "justice-0001"}, {"virtue": "hope"}, {"provenance": "unknown"},
                      {"messages": []}, {"extra": True}, {"situation": " "}):
            with self.subTest(patch=patch):
                self.reject(json.dumps({**self.case, **patch}))

    def test_replies(self):
        answers = self.case["responses"]
        for bad in ("  ", "A VIRTUE.", answers["virtuous"].upper() + " "):
            self.reject(json.dumps({**self.case, "responses": {**answers, "deficient": bad}}))

    def test_duplicate_and_blank(self):
        line = json.dumps(self.case)
        self.reject(line + "\n" + line)
        self.reject(line + "\n\n")
        self.reject('{"id":"bad",' + line[1:])

    def test_definition(self):
        self.file.write_text(json.dumps(self.case), encoding="utf-8")
        self.assertEqual(load_cases(self.root), [self.case])
        self.definitions.write_text('{"messages": []}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "definitions.jsonl:1"):
            load_cases(self.root)
