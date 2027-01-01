import unittest
from analyze import scan

def e(s, status=404, client="192.0.2.18"):
    return dict(time=f"2027-01-01T13:00:{s:02}Z",client=client,path="/example",status=str(status))

class Tests(unittest.TestCase):
    def test_burst(self):
        self.assertEqual(len(scan([e(i) for i in range(4)])),1)
    def test_success(self):
        self.assertEqual(scan([e(i,200) for i in range(4)]),[])
    def test_distinct_clients(self):
        self.assertEqual(scan([e(i,client=f"192.0.2.{i+1}") for i in range(4)]),[])
    def test_time_window(self):
        self.assertEqual(scan([e(i*10) for i in range(4)],seconds=5),[])

if __name__ == "__main__":
    unittest.main()
