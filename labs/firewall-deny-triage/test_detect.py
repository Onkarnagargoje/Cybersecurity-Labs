import unittest
from detect import detect

def e(i,port,action="DENY",dst="192.0.2.9",protocol="TCP"):
    return dict(timestamp=f"2027-01-01T12:00:{i:02}Z",src_ip="198.51.100.7",dst_ip=dst,protocol=protocol,dst_port=str(port),action=action)

class Tests(unittest.TestCase):
    def test_distinct(self):
        self.assertEqual(len(detect([e(i,i+20) for i in range(4)])),1)
    def test_same_port(self):
        self.assertEqual(detect([e(i,443) for i in range(4)]),[])
    def test_allow_not_counted(self):
        self.assertEqual(detect([e(i,i+20,"ALLOW") for i in range(4)]),[])
    def test_separate_destinations(self):
        self.assertEqual(detect([e(i,i+20,dst=f"192.0.2.{i+1}") for i in range(4)]),[])
    def test_protocols_separate(self):
        self.assertEqual(detect([e(i,i+20,protocol="TCP" if i<2 else "UDP") for i in range(4)]),[])
    def test_invalid_port(self):
        with self.assertRaises(ValueError):
            detect([e(1,70000)])

if __name__ == "__main__":
    unittest.main()
