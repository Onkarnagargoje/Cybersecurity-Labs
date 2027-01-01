"""AI-assisted SOC exercise: group repeated alerts without discarding evidence.

Run: python -m unittest discover -v
Synthetic alert tuples: (epoch seconds, rule, asset, evidence ID).
Group by rule and asset within a bounded window anchored on the first alert.
Keep all evidence IDs; never suppress distinct assets or unrelated rules.
Review repeated occurrences before deciding whether to escalate.
"""
from collections import defaultdict
import unittest


def group_alerts(alerts, window_seconds=300):
    if window_seconds < 0:
        raise ValueError("window must be nonnegative")
    active = {}
    groups = []
    evidence_seen = set()
    for ts, rule, asset, evidence in sorted(alerts):
        if evidence in evidence_seen:
            raise ValueError("duplicate evidence ID")
        evidence_seen.add(evidence)
        key = (rule, asset)
        group = active.get(key)
        if group is None or ts - group["first"] > window_seconds:
            group = {"rule": rule, "asset": asset, "first": ts,
                     "last": ts, "evidence": []}
            groups.append(group)
            active[key] = group
        group["last"] = ts
        group["evidence"].append(evidence)
    return groups


class DedupTests(unittest.TestCase):
    def test_group_and_preserve(self):
        groups = group_alerts([(5, "r", "host", "b"), (0, "r", "host", "a")])
        self.assertEqual(groups[0]["evidence"], ["a", "b"])
        self.assertEqual(groups[0]["last"], 5)

    def test_distinct_assets_and_rules(self):
        self.assertEqual(len(group_alerts([(0, "r", "h1", "a"),
                                           (0, "r", "h2", "b"),
                                           (0, "s", "h1", "c")])), 3)

    def test_anchored_window(self):
        groups = group_alerts([(0, "r", "h", "a"), (300, "r", "h", "b"),
                               (301, "r", "h", "c")])
        self.assertEqual([len(g["evidence"]) for g in groups], [2, 1])

    def test_duplicate_id(self):
        with self.assertRaises(ValueError):
            group_alerts([(0, "r", "h", "a"), (1, "r", "h", "a")])

    def test_empty(self):
        self.assertEqual(group_alerts([]), [])


if __name__ == "__main__":
    unittest.main()
