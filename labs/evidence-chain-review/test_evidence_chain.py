"""Evidence chain consistency — AI-assisted defensive cybersecurity exercise.

Validate synthetic evidence transfer records for continuity and integrity metadata. All test data is synthetic.
Run: python -m unittest discover -v (from this lab directory).
Analyst limitations: This checks declared metadata, not actual file hashes, identity, signatures or legal admissibility. Preserve originals and use authorized evidence handling procedures.
"""
import re
import unittest

def audit(initial_owner, transfers):
    """Rows: (timestamp, sender, receiver, SHA-256 hex); return inconsistencies."""
    owner = initial_owner
    last_ts = None
    digest = None
    issues = []
    for i,(ts,sender,receiver,sha) in enumerate(transfers,1):
        if last_ts is not None and ts < last_ts:
            issues.append((i,"out_of_order"))
        if sender != owner:
            issues.append((i,"custody_gap"))
        if not receiver:
            issues.append((i,"missing_receiver"))
        if not isinstance(sha,str) or not re.fullmatch("[0-9a-fA-F]{64}",sha):
            issues.append((i,"invalid_digest"))
        elif digest is None:
            digest = sha.lower()
        elif sha.lower() != digest:
            issues.append((i,"digest_changed"))
        owner, last_ts = receiver, ts
    return issues

class EvidenceTests(unittest.TestCase):
    def test_continuous(self):
        self.assertEqual(audit("a",[(1,"a","b","a"*64),(2,"b","c","A"*64)]),[])
    def test_gap_and_digest(self):
        self.assertEqual(audit("a",[(1,"a","b","a"*64),(2,"x","c","b"*64)]),[(2,"custody_gap"),(2,"digest_changed")])
    def test_order(self):
        self.assertEqual(audit("a",[(2,"a","b","a"*64),(1,"b","c","a"*64)]),[(2,"out_of_order")])
    def test_invalid_digest(self):
        self.assertEqual(audit("a",[(1,"a","b","bad")]),[(1,"invalid_digest")])

if __name__ == "__main__":
    unittest.main()
