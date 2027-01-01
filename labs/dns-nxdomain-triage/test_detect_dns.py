import unittest
from detect_dns import detect

def event(i, query, client="192.0.2.3", code="NXDOMAIN"):
    return dict(timestamp=f"2027-01-01T10:{i:02}:00Z", client_ip=client, query=query, rcode=code)

class DetectionTests(unittest.TestCase):
    def test_burst(self):
        self.assertEqual(len(detect([event(i, f"{i}.example") for i in range(4)])), 1)
    def test_repeated_typo(self):
        self.assertEqual(detect([event(i, "typo.example") for i in range(4)]), [])
    def test_sparse(self):
        self.assertEqual(detect([event(i * 6, f"{i}.example") for i in range(4)]), [])
    def test_success(self):
        self.assertEqual(detect([event(i, f"{i}.example", code="NOERROR") for i in range(4)]), [])
    def test_separate_clients(self):
        self.assertEqual(detect([event(i, f"{i}.example", client=f"192.0.2.{i+1}") for i in range(4)]), [])
    def test_case_normalization(self):
        self.assertEqual(detect([event(i, q) for i,q in enumerate(["Abc.example","abc.example.","ABC.example","abc.example"])]), [])

if __name__ == "__main__":
    unittest.main()
