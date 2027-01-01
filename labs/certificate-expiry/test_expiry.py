"""AI-assisted offline SOC exercise: prioritize certificate expiry risk.

Run: python -m unittest discover -v
Input is an authorized inventory of service names and UTC expiry dates.
Use a fixed as-of date in investigations for reproducibility.
No connections or certificate retrieval are performed.
Verify inventory freshness, certificate ownership and renewal plans.
"""
from datetime import date
import unittest


def expiry_review(inventory, as_of, warn_days=30):
    """Return deterministically ordered expired/expiring rows."""
    if warn_days < 0:
        raise ValueError("warning window cannot be negative")
    if not isinstance(as_of, date):
        raise TypeError("as_of must be a date")
    results = []
    seen = set()
    for service, expiry in inventory:
        if service in seen:
            raise ValueError("duplicate service inventory entry")
        seen.add(service)
        days = (date.fromisoformat(expiry) - as_of).days
        if days <= warn_days:
            status = "expired" if days < 0 else "expires_today" if days == 0 else "expiring"
            results.append((days, service, status))
    return sorted(results)


class ExpiryTests(unittest.TestCase):
    def test_statuses_and_order(self):
        inventory = [("api.example.test", "2027-01-31"),
                     ("legacy.example.test", "2026-12-31"),
                     ("web.example.test", "2027-01-01"),
                     ("healthy.example.test", "2027-02-01")]
        self.assertEqual(expiry_review(inventory, date(2027, 1, 1)), [
            (-1, "legacy.example.test", "expired"),
            (0, "web.example.test", "expires_today"),
            (30, "api.example.test", "expiring")])

    def test_empty(self):
        self.assertEqual(expiry_review([], date(2027, 1, 1)), [])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            expiry_review([("x", "2027-01-01")] * 2, date(2027, 1, 1))

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            expiry_review([("x", "2027-02-30")], date(2027, 1, 1))

    def test_zero_warning(self):
        self.assertEqual(expiry_review([("x", "2027-01-02")], date(2027, 1, 1), 0), [])


if __name__ == "__main__":
    unittest.main()
