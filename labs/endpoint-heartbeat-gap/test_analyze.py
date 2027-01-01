import unittest
from analyze import scan

def e(host,time):
    return dict(host=host,time=time)
class Tests(unittest.TestCase):
    def test_stale(self):
        self.assertEqual(scan([e("a","2027-01-01T11:30:00Z")])[0]["minutes_missing"],30)
    def test_recent(self):
        self.assertEqual(scan([e("a","2027-01-01T11:59:00Z")]),[])
    def test_latest(self):
        self.assertEqual(scan([e("a","2027-01-01T11:30:00Z"),e("a","2027-01-01T11:59:00Z")]),[])
    def test_future(self):
        self.assertEqual(scan([e("a","2027-01-01T12:01:00Z")]),[])

if __name__ == "__main__":
    unittest.main()
