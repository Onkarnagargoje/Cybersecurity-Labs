"""Security event field validation: AI-assisted defensive SOC lab.
Identify malformed security event records before ingestion. All examples are synthetic.
Run: python -m unittest discover -v
Limitations: A schema check cannot establish event authenticity or completeness. Preserve the raw record when investigating malformed fields.
"""
from datetime import datetime
import unittest

def validate(events):
    issues = {}
    for index, event in enumerate(events):
        problems = []
        for key in ("event_id","source","event_type"):
            if not isinstance(event.get(key), str) or not event[key].strip():
                problems.append(key)
        try:
            ts = datetime.fromisoformat(event["timestamp"].replace("Z","+00:00"))
            if ts.utcoffset() is None:
                problems.append("timestamp_timezone")
        except (KeyError, ValueError, TypeError, AttributeError):
            problems.append("timestamp")
        if problems:
            issues[index] = problems
    return issues

class FieldTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate([dict(event_id="1",source="synthetic",event_type="auth",timestamp="2027-01-02T00:00:00Z")]), {})
    def test_missing(self):
        self.assertEqual(validate([{}]), {0:["event_id","source","event_type","timestamp"]})
    def test_naive_timestamp(self):
        x=dict(event_id="1",source="synthetic",event_type="auth",timestamp="2027-01-02T00:00:00")
        self.assertEqual(validate([x]), {0:["timestamp_timezone"]})
    def test_invalid_timestamp(self):
        x=dict(event_id="1",source="synthetic",event_type="auth",timestamp="bad")
        self.assertEqual(validate([x]), {0:["timestamp"]})

if __name__ == "__main__":
    unittest.main()
