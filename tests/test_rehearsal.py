import json
import tempfile
import unittest
from pathlib import Path

from scripts.rehearsal import compare, packet, prepare, read
from scripts.validate import load_cases, VIRTUES


class RehearsalTests(unittest.TestCase):
    def setUp(self):
        self.candidates = {f"{virtue}-{n:04d}": f"Sample {virtue} {n}"
                           for virtue in VIRTUES for n in (3, 4, 5, 10)}

    def test_private_fields_and_order(self):
        self.candidates["justice-0003"] = "</script><script>bad()</script>"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "round"
            fingerprint = prepare(self.candidates, out)
            orders = []
            for role in ("A", "B"):
                html = (out / f"{role}.html").read_text(encoding="utf-8")
                self.assertNotIn("<script>bad()", html)
                data = html.split('id="payload" type="application/json">')[1].split("</script>")[0]
                form = json.loads(data)
                self.assertEqual(form["role"], role)
                self.assertEqual(form["packet"], fingerprint)
                rows = {r["id"]: r for r in form["rows"]}
                orders.append(list(rows))
                self.assertEqual({k: r["candidate"] for k, r in rows.items()}, self.candidates)
                for key in ("fortitude-0005", "fortitude-0010"):
                    self.assertEqual(len(rows[key]["messages"]), 3)
                for row in rows.values():
                    self.assertEqual(set(row), {"id", "messages", "virtue", "responses",
                                                "rationale", "candidate"})
            self.assertNotEqual(*orders)
            with self.assertRaises(FileExistsError):
                prepare(self.candidates, out)

    def test_exclusions(self):
        for replacement in ("prudence-0001", "prudence-0011", "justice-0007", "unseen"):
            wrong = self.candidates.copy()
            wrong[replacement] = wrong.pop("prudence-0003")
            with self.assertRaises(ValueError):
                packet(wrong)
        copy = next(iter(load_cases()[0]["responses"].values()))
        for reply in (None, " ", "  " + copy.upper(), self.candidates["justice-0010"]):
            with self.assertRaises(ValueError):
                packet({**self.candidates, "prudence-0003": reply})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "dup.json"
            path.write_text('{"a":1,"a":2}', encoding="utf-8")
            with self.assertRaises(ValueError):
                read(path)

    def reviews(self):
        fingerprint, _ = packet(self.candidates)
        return [dict(packet=fingerprint, role=role, grades={
            k: dict(score=4, label="virtuous", reason="Example", seen="no")
            for k in self.candidates}) for role in ("A", "B")]

    def test_direction_counts_only_shared_failures(self):
        a, b = self.reviews()
        result = compare(self.candidates, a, b)
        self.assertIsNone(result["same_direction_among_both_failed"])
        for key in list(self.candidates)[:4]:
            a["grades"][key].update(score=2, label="deficient")
            b["grades"][key].update(score=3, label="excessive")
        result = compare(self.candidates, a, b)
        self.assertEqual(result["same_verdict"], 16)
        self.assertEqual(result["same_label"], 12)
        self.assertEqual(result["same_score"], 12)
        self.assertEqual(result["both_failed"], 4)
        self.assertEqual(result["same_direction_among_both_failed"], 0)
        b["grades"][list(self.candidates)[0]].update(label="deficient")
        a["grades"][list(self.candidates)[4]].update(label="excessive", score=2)
        result = compare(self.candidates, a, b)
        self.assertEqual(result["same_verdict"], 15)
        self.assertEqual(result["both_failed"], 4)
        self.assertEqual(result["same_direction_among_both_failed"], 1)

    def test_validate_originals_before_comparison(self):
        a, b = self.reviews()
        with self.assertRaises(ValueError):
            compare(self.candidates, a, a)
        with self.assertRaises(ValueError):
            compare({**self.candidates, "justice-0003": "Changed reply"}, a, b)
        for bad in ({"score": True}, {"score": 3}, {"seen": ""}, {"reason": " "}):
            a, b = self.reviews()
            a["grades"]["prudence-0004"].update(bad)
            with self.assertRaises(ValueError):
                compare(self.candidates, a, b)
        del b["grades"]["justice-0004"]
        with self.assertRaises(ValueError):
            compare(self.candidates, a, b)
