"""Alert triage quality metrics — AI-assisted defensive cybersecurity exercise.

Calculate detection precision and review backlog by rule on labeled synthetic cases. All test data is synthetic.
Run: python -m unittest discover -v (from this lab directory).
Analyst limitations: Precision only describes reviewed cases, not recall or detection coverage; pending verdicts are excluded from the denominator.
"""
from collections import defaultdict
import unittest

def metrics(cases):
    """Rows: (case_id, rule, verdict); verdict tp, fp, or pending."""
    seen = set()
    groups = defaultdict(lambda: {"tp":0,"fp":0,"pending":0})
    for case,rule,verdict in cases:
        if case in seen or verdict not in {"tp","fp","pending"}:
            raise ValueError("duplicate case or unknown verdict")
        seen.add(case)
        groups[rule][verdict] += 1
    result = {}
    for rule,counts in groups.items():
        reviewed = counts["tp"]+counts["fp"]
        result[rule] = dict(counts, precision=counts["tp"]/reviewed if reviewed else None)
    return result

class QualityTests(unittest.TestCase):
    def test_precision_and_pending(self):
        self.assertEqual(metrics([("1","r","tp"),("2","r","fp"),("3","r","pending")]),{"r":{"tp":1,"fp":1,"pending":1,"precision":0.5}})
    def test_pending_only(self):
        self.assertIsNone(metrics([("1","r","pending")])["r"]["precision"])
    def test_distinct_rules(self):
        self.assertEqual(metrics([("1","a","tp"),("2","b","fp")])["b"]["precision"],0)
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            metrics([("1","r","tp"),("1","r","fp")])

if __name__ == "__main__":
    unittest.main()
