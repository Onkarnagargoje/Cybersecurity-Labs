"""Backup recovery readiness review — AI-assisted defensive cybersecurity exercise.

Check synthetic backup inventory against age and restore-test requirements. All test data is synthetic.
Run: python -m unittest discover -v (from this lab directory).
Analyst limitations: Backup timestamps do not prove recoverability. Validate recovery objectives and restore-test evidence through an authorized process.
"""
from datetime import date
import unittest

def readiness(rows, as_of, backup_max=1, restore_max=90):
    """Rows: (asset, last_successful_backup, last_restore_test); dates or None."""
    if min(backup_max,restore_max) < 0:
        raise ValueError("negative age limit")
    alerts = {}
    seen = set()
    for asset, backup, restore in rows:
        if asset in seen:
            raise ValueError("duplicate asset")
        seen.add(asset)
        problems = []
        for name, value, limit in (("backup",backup,backup_max),("restore",restore,restore_max)):
            if value is None:
                problems.append(name+"_missing")
                continue
            age = (as_of-date.fromisoformat(value)).days
            if age < 0:
                raise ValueError("future evidence date")
            if age > limit:
                problems.append(name+"_stale")
        if problems:
            alerts[asset] = problems
    return alerts

class BackupTests(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(readiness([("a",None,None)],date(2027,1,1)),{"a":["backup_missing","restore_missing"]})
    def test_stale(self):
        self.assertEqual(readiness([("a","2026-12-25","2026-01-01")],date(2027,1,1)),{"a":["backup_stale","restore_stale"]})
    def test_healthy(self):
        self.assertEqual(readiness([("a","2026-12-31","2026-12-01")],date(2027,1,1)),{})
    def test_future_date(self):
        with self.assertRaises(ValueError):
            readiness([("a","2027-01-02",None)],date(2027,1,1))

if __name__ == "__main__":
    unittest.main()
