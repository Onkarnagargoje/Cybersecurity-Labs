"""Log ingestion latency review — AI-assisted defensive cybersecurity exercise.

Detect delayed or clock-skewed events from synthetic timestamps. All test data is synthetic.
Run: python -m unittest discover -v (from this lab directory).
Analyst limitations: Check collector queues and clock synchronization; delayed events may have benign buffering causes. No production logs used.
"""
from collections import defaultdict
import unittest

def assess(events, max_lag=60):
    """Rows: (source, event_epoch, ingest_epoch)."""
    if max_lag < 0:
        raise ValueError("negative lag limit")
    counts = defaultdict(lambda: {"normal":0,"delayed":0,"clock_skew":0})
    for source, generated, ingested in events:
        latency = ingested - generated
        state = "clock_skew" if latency < 0 else "delayed" if latency > max_lag else "normal"
        counts[source][state] += 1
    return dict(counts)

class LatencyTests(unittest.TestCase):
    def test_three_states(self):
        self.assertEqual(assess([("a",0,61),("a",0,60),("a",5,4)]),{"a":{"normal":1,"delayed":1,"clock_skew":1}})
    def test_sources(self):
        self.assertEqual(set(assess([("a",1,1),("b",2,2)])),{"a","b"})
    def test_empty(self):
        self.assertEqual(assess([]),{})
    def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            assess([], -1)

if __name__ == "__main__":
    unittest.main()
