"""Incident handoff validation — AI-assisted defensive cybersecurity exercise.

Check that synthetic shift handoffs include actionable evidence and owners. All test data is synthetic.
Run: python -m unittest discover -v (from this lab directory).
Analyst limitations: A checklist validates completeness, not truth or response quality. Keep evidence references access-controlled and avoid including real personal data.
"""
import unittest

REQUIRED = ("incident_id","summary","owner","next_action","evidence_ref")

def review(records):
    issues = {}
    seen = set()
    for row in records:
        incident = row.get("incident_id")
        if not isinstance(incident,str) or not incident.strip():
            raise ValueError("missing incident identifier")
        if incident in seen:
            raise ValueError("duplicate incident identifier")
        seen.add(incident)
        missing = [key for key in REQUIRED if not isinstance(row.get(key),str) or not row[key].strip()]
        if missing:
            issues[incident] = missing
    return issues

class HandoffTests(unittest.TestCase):
    def test_complete(self):
        self.assertEqual(review([dict(incident_id="SYN-1",summary="Synthetic alert",owner="analyst",next_action="Review",evidence_ref="case-1")]),{})
    def test_missing(self):
        self.assertEqual(review([{"incident_id":"SYN-2","summary":"Review","owner":" "}]),{"SYN-2":["owner","next_action","evidence_ref"]})
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            review([{"incident_id":"x"},{"incident_id":"x"}])
    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            review([{}])

if __name__ == "__main__":
    unittest.main()
