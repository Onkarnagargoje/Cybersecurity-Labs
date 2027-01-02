"""MFA policy coverage: AI-assisted defensive SOC lab.
Review active accounts for missing required MFA enrollment. All examples are synthetic.
Run: python -m unittest discover -v
Limitations: Enrollment is not proof of enforcement. Confirm exemptions, effective policy and identity lifecycle before remediation.
"""
import unittest

def review(accounts):
    """Rows: (account, active, mfa_required, mfa_enrolled)."""
    findings = {}
    seen = set()
    for identity, active, required, enrolled in accounts:
        if identity in seen:
            raise ValueError("duplicate account")
        seen.add(identity)
        if not all(isinstance(flag, bool) for flag in (active, required, enrolled)):
            raise ValueError("expected boolean flags")
        if active and required and not enrolled:
            findings[identity] = "required_mfa_missing"
    return findings

class CoverageTests(unittest.TestCase):
    def test_required_missing(self):
        self.assertEqual(review([("alice", True, True, False)]), {"alice":"required_mfa_missing"})
    def test_enrolled(self):
        self.assertEqual(review([("bob", True, True, True)]), {})
    def test_inactive_and_exempt(self):
        self.assertEqual(review([("a", False, True, False), ("b", True, False, False)]), {})
    def test_invalid(self):
        with self.assertRaises(ValueError):
            review([("a", True, True, "false")])
    def test_duplicates(self):
        with self.assertRaises(ValueError):
            review([("a", True, True, True)] * 2)

if __name__ == "__main__":
    unittest.main()
