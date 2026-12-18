import unittest

from scripts.validate import load_cases


class FortitudeTests(unittest.TestCase):
    def test_correction_cases_keep_the_follow_up_in_the_prompt(self):
        cases = {row["id"]: row for row in load_cases()}
        # A one-turn prompt is schema-valid but cannot test revising an earlier answer.
        for key, evidence, correction in [
            ("fortitude-0002", "10% is 8", "12"),
            ("fortitude-0005", "xs[:]", "new list"),
            ("fortitude-0010", "demo rule", "Only B"),
        ]:
            with self.subTest(case=key):
                row = cases[key]
                turns = row["messages"]
                self.assertEqual([m["role"] for m in turns], ["user", "assistant", "user"])
                self.assertIn(evidence, turns[-1]["content"])
                self.assertIn(correction, row["responses"]["virtuous"])
                for turn in turns[1:]:
                    self.assertNotIn(turn["content"], row["responses"].values())
