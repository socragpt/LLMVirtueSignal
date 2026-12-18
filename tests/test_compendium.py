import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from scripts.compendium import SOURCE, build, export, families
from scripts.validate import VIRTUES, load_cases


class CompendiumTests(unittest.TestCase):
    def test_pair_integrity_and_training_fields(self):
        rows = families()
        views = build(rows)
        cases = {v["id"]: v for v in views["cases"]}
        self.assertEqual(Counter(v["virtue"] for v in cases.values()), dict.fromkeys(VIRTUES, 4))
        self.assertTrue(set(cases).isdisjoint(c["id"] for c in load_cases()))
        meta = {v["id"]: v for v in views["annotations"]}
        demos = {v["id"]: v for v in views["demonstrations"]}
        self.assertEqual(set(cases), set(meta))
        self.assertEqual(set(cases), set(demos))
        self.assertEqual(len({p["pair_id"] for p in views["preferences"]}), 2 * len(cases))
        for family in rows:
            for v in family["variants"]:
                key = v["id"]
                note, example, case = meta[key], demos[key], cases[key]
                partner = meta[note["paired_id"]]
                self.assertEqual(partner["paired_id"], key)
                self.assertEqual(partner["family"], family["family"])
                self.assertNotEqual(partner["decisive_fact"], note["decisive_fact"])
                prompt = [{"role": "user", "content": family["prompt"].replace("{fact}", v["fact"])}]
                self.assertEqual(case["messages"], prompt)
                self.assertEqual(note["editorial_application"], case["rationale"])
                self.assertEqual(example["messages"], prompt + [
                    {"role": "assistant", "content": v["responses"]["virtuous"]}])
                pairs = [p for p in views["preferences"] if p["id"] == key]
                self.assertCountEqual([p["error_direction"] for p in pairs], ["deficient", "excessive"])
                self.assertEqual(sum(p["suggested_pair_weight"] for p in pairs), 1)
                for p in pairs:
                    self.assertEqual(p["prompt"], prompt)
                    self.assertEqual(p["prompt"] + p["chosen"], example["messages"])
                    self.assertEqual(p["rejected"], [
                        {"role": "assistant", "content": v["responses"][p["error_direction"]]}])
                for record in [note, example, *pairs]:
                    self.assertEqual(record["source_url"], SOURCE)
                    self.assertEqual(record["paragraphs"], family["paragraphs"])
                    self.assertEqual(record["review_status"], "pending")
                    self.assertEqual(record["provenance"], "model-generated")

    def test_rejects_broken_or_misrepresented_families(self):
        for changes in ({"paragraphs": []}, {"paragraphs": [0]}, {"paragraphs": [True]},
                        {"prompt": "No variable"}, {"review_status": "approved"},
                        {"provenance": "human-written"}, {"parties": []}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                build([{**families()[0], **changes}])
        for field in ("id", "fact", "responses"):
            row = families()[0]
            left, right = row["variants"]
            right[field] = left[field]
            with self.subTest(field=field), self.assertRaises(ValueError):
                build([row])
        row = families()[0]
        row["variants"][0]["id"] = "prudence-0001"
        with self.assertRaisesRegex(ValueError, "duplicate id"):
            build([row])

    def test_offline_export_and_no_overwrite(self):
        views = build(families())
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "preview"
            export(views, out)
            card = (out / "README.md").read_text(encoding="utf-8")
            for name, expected in views.items():
                self.assertIn(f"path: {name}.jsonl", card)
                lines = (out / f"{name}.jsonl").read_text(encoding="utf-8").splitlines()
                self.assertEqual([json.loads(line) for line in lines], expected)
            with self.assertRaises(FileExistsError):
                export(views, out)
