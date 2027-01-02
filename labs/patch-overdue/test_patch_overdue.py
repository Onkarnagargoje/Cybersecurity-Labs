"""Patch SLA review — AI-assisted defensive cybersecurity exercise.

Identify overdue security patches from an offline inventory. All test data is synthetic.
Run: python -m unittest discover -v (from this lab directory).
Analyst limitations: Confirm patch applicability, maintenance windows and compensating controls. Fixed status must come from a reliable inventory; this is not a vulnerability scanner.
"""
from datetime import date
import unittest

def overdue(rows, as_of, sla=None):
    """Rows: (asset, advisory, severity, disclosure_date, fixed)."""
    sla = {"critical":7, "high":30, "medium":60, "low":90} if sla is None else sla
    result = []
    seen = set()
    for asset, advisory, severity, published, fixed in rows:
        key = asset, advisory
        if key in seen:
            raise ValueError("duplicate asset/advisory")
        seen.add(key)
        age = (as_of - date.fromisoformat(published)).days
        if age < 0 or severity not in sla or sla[severity] < 0:
            raise ValueError("invalid severity, deadline or date")
        if not fixed and age > sla[severity]:
            result.append((asset, advisory, age - sla[severity]))
    return sorted(result, key=lambda r: (-r[2], r[0], r[1]))

class PatchTests(unittest.TestCase):
    def test_overdue(self):
        self.assertEqual(overdue([("pc","SYN-1","critical","2026-12-20",False)],date(2027,1,1)),[("pc","SYN-1",5)])
    def test_exact_deadline(self):
        self.assertEqual(overdue([("pc","SYN-1","critical","2026-12-25",False)],date(2027,1,1)),[])
    def test_fixed(self):
        self.assertEqual(overdue([("pc","SYN-1","critical","2026-12-01",True)],date(2027,1,1)),[])
    def test_future(self):
        with self.assertRaises(ValueError):
            overdue([("pc","SYN-1","critical","2027-02-01",False)],date(2027,1,1))

if __name__ == "__main__":
    unittest.main()
