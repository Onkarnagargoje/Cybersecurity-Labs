import unittest
from analyze import scan

def e(user="demo", source="192.0.2.1", event="LOCKOUT"):
    return dict(account=user,source=source,event=event)
class Tests(unittest.TestCase):
    def test_count(self):
        self.assertEqual(scan([e(),e("DEMO"),e(source="192.0.2.2")])[0]["lockouts"],3)
    def test_source_dedup(self):
        self.assertEqual(scan([e(),e(),e()])[0]["sources"],["192.0.2.1"])
    def test_success_ignored(self):
        self.assertEqual(scan([e(event="SUCCESS")]*4),[])
    def test_different_accounts(self):
        self.assertEqual(scan([e(str(i)) for i in range(4)]),[])

if __name__ == "__main__":
    unittest.main()
