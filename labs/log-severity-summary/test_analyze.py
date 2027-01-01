import unittest
from analyze import scan

def e(source="siem",severity="high"):
    return dict(source=source,severity=severity)
class Tests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(scan([e(),e()])["counts"],{"high":2})
    def test_normalized(self):
        self.assertEqual(scan([e(severity=" HIGH ")])["counts"],{"high":1})
    def test_unknown(self):
        self.assertEqual(scan([e(severity="unexpected")])["unknown_events"],1)
    def test_sources(self):
        self.assertEqual(scan([e("one"),e("two")])["by_source"],{"one":{"high":1},"two":{"high":1}})

if __name__ == "__main__":
    unittest.main()
