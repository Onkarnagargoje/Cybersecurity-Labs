"""AI-assisted SOC exercise: correlate repeated login failures with a success.

Run: python -m unittest discover -v
Synthetic example: 3 failures from 192.0.2.10 followed by success for alice.
Analyst: verify MFA, source ownership, and legitimate password recovery.
A match is a triage lead, not proof of account compromise.
"""
from collections import defaultdict, deque
import unittest


def correlate(events, threshold=3, window=300):
    """Events are (epoch seconds, account, source IP, result)."""
    if threshold < 1 or window < 1:
        raise ValueError("threshold and window must be positive")
    failures = defaultdict(deque)
    alerts = []
    for ts, account, src, result in sorted(events, key=lambda e: e[0]):
        key = (account, src)
        if result not in {"failure", "success"}:
            raise ValueError("unknown authentication result")
        q = failures[key]
        while q and ts - q[0] > window:
            q.popleft()
        if result == "failure":
            q.append(ts)
        else:
            if len(q) >= threshold:
                alerts.append((ts, account, src, len(q)))
            q.clear()
    return alerts


class AuthSequenceTests(unittest.TestCase):
    def test_match(self):
        failures = [(i, "alice", "192.0.2.10", "failure") for i in (1, 2, 3)]
        self.assertEqual(correlate(failures + [(4, "alice", "192.0.2.10", "success")]),
                         [(4, "alice", "192.0.2.10", 3)])

    def test_expired(self):
        self.assertEqual(correlate([(i, "a", "x", "failure") for i in range(3)]
                                   + [(400, "a", "x", "success")]), [])

    def test_isolated_source(self):
        self.assertEqual(correlate([(i, "a", "x", "failure") for i in range(3)]
                                   + [(4, "a", "y", "success")]), [])

    def test_success_resets(self):
        failures = [(i, "a", "x", "failure") for i in range(3)]
        self.assertEqual(len(correlate(failures + [(4, "a", "x", "success"),
                                                  (5, "a", "x", "success")])), 1)

    def test_window_boundary(self):
        self.assertEqual(len(correlate([(0, "a", "x", "failure"),
                                        (300, "a", "x", "success")], 1)), 1)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            correlate([], threshold=0)


if __name__ == "__main__":
    unittest.main()
