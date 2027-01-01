import unittest
from analyze import scan

def e(group="Domain Admins",action="ADD",ticket=""):
    return dict(time="2027-01-01T00:00:00Z",actor="admin",member="user",group=group,action=action,ticket=ticket)
class Tests(unittest.TestCase):
    def test_privileged_add(self):
        self.assertEqual(len(scan([e()])),1)
    def test_regular_group(self):
        self.assertEqual(scan([e("Help Desk")]),[])
    def test_removal(self):
        self.assertEqual(scan([e(action="REMOVE")]),[])
    def test_casefold(self):
        self.assertEqual(len(scan([e(" SECURITY ADMINS ")])),1)

if __name__ == "__main__":
    unittest.main()
