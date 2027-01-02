"""Dormant account review: AI-assisted defensive SOC lab.
Flag active synthetic identities with stale or missing sign-in history. All examples are synthetic.
Run: python -m unittest discover -v
Limitations: Account age, service identities and access review exceptions matter. A finding does not justify automatically disabling an identity.
"""
from datetime import date
import unittest

def review(accounts, as_of, stale_days=90):
    """Rows: (account, enabled, last_login_date_or_none)."""
    if stale_days < 0:
        raise ValueError("negative threshold")
    result = {}
    seen = set()
    for account, enabled, last_login in accounts:
        if account in seen:
            raise ValueError("duplicate identity")
        seen.add(account)
        if not enabled:
            continue
        if last_login is None:
            result[account] = "no_login_evidence"
            continue
        age = (as_of - date.fromisoformat(last_login)).days
        if age < 0:
            raise ValueError("future login date")
        if age > stale_days:
            result[account] = "dormant"
    return result

class DormantTests(unittest.TestCase):
    def test_dormant(self):
        self.assertEqual(review([("a",True,"2026-01-01")],date(2027,1,1)),{"a":"dormant"})
    def test_missing(self):
        self.assertEqual(review([("b",True,None)],date(2027,1,1)),{"b":"no_login_evidence"})
    def test_disabled_and_recent(self):
        self.assertEqual(review([("a",False,None),("b",True,"2026-12-31")],date(2027,1,1)),{})
    def test_future(self):
        with self.assertRaises(ValueError):
            review([("a",True,"2027-01-02")],date(2027,1,1))

if __name__ == "__main__":
    unittest.main()
