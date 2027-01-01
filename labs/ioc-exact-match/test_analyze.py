import unittest
from analyze import scan

def e(record,kind,value):
    return dict(record_type=record,kind=kind,value=value,label="synthetic")
class Tests(unittest.TestCase):
    def test_domain_normalization(self):
        self.assertEqual(len(scan([e("indicator","domain","a.example"),e("event","domain","A.EXAMPLE.")])),1)
    def test_exact_match(self):
        self.assertEqual(scan([e("indicator","domain","a.example"),e("event","domain","sub.a.example")]),[])
    def test_ip(self):
        self.assertEqual(len(scan([e("indicator","ip","192.0.2.1"),e("event","ip","192.0.2.1")])),1)
    def test_bad_hash(self):
        with self.assertRaises(ValueError):
            scan([e("indicator","sha256","bad")])

if __name__ == "__main__":
    unittest.main()
