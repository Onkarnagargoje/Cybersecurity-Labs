import unittest
from analyze import scan

def e(priority="critical",created="2027-01-01T11:30:00Z",status="open"):
    return dict(incident="INC-demo",priority=priority,created=created,status=status)
class Tests(unittest.TestCase):
    def test_overdue(self):
        self.assertEqual(scan([e()])[0]["minutes_overdue"],15)
    def test_recent(self):
        self.assertEqual(scan([e(created="2027-01-01T11:58:00Z")]),[])
    def test_closed(self):
        self.assertEqual(scan([e(status="resolved")]),[])
    def test_boundary(self):
        self.assertEqual(scan([e(created="2027-01-01T11:45:00Z")]),[])

if __name__ == "__main__":
    unittest.main()
