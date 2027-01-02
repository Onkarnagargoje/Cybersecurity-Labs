"""Asset ownership coverage — AI-assisted defensive cybersecurity exercise.

Find missing, unknown or inactive owners in synthetic asset records. All test data is synthetic.
Run: python -m unittest discover -v (from this lab directory).
Analyst limitations: Asset IDs and people are fictional. Confirm ownership with the authorized configuration inventory; do not automatically revoke access.
"""
import unittest

def coverage(assets, directory):
    """Assets: (asset_id, owner_id); directory maps owner_id to active bool."""
    issues = {}
    seen = set()
    for asset, owner in assets:
        if asset in seen:
            raise ValueError("duplicate asset")
        seen.add(asset)
        if not owner:
            issues[asset] = "missing_owner"
        elif owner not in directory:
            issues[asset] = "unknown_owner"
        elif not directory[owner]:
            issues[asset] = "inactive_owner"
    return issues

class OwnershipTests(unittest.TestCase):
    def test_issues(self):
        self.assertEqual(coverage([("a",None),("b","unknown"),("c","left"),("d","active")],{"left":False,"active":True}),{"a":"missing_owner","b":"unknown_owner","c":"inactive_owner"})
    def test_empty(self):
        self.assertEqual(coverage([],{}),{})
    def test_healthy(self):
        self.assertEqual(coverage([("a","active")],{"active":True}),{})
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            coverage([("a","x"),("a","y")],{})

if __name__ == "__main__":
    unittest.main()
