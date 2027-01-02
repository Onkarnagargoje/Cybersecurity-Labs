"""Service inventory policy review — AI-assisted defensive cybersecurity exercise.

Compare declared host services against an approved protocol/port baseline. All test data is synthetic.
Run: python -m unittest discover -v (from this lab directory).
Analyst limitations: Inventory comparison only; no network scanning. Verify whether a service is authorized, whether the inventory is current and whether the port is externally reachable.
"""
import unittest

def policy_review(services, approved):
    """Rows: (asset, protocol, port); approved is per-asset iterable of pairs."""
    expected = {asset:{(proto.lower(),port) for proto,port in rules} for asset,rules in approved.items()}
    unexpected = set()
    unknown = set()
    for asset, proto, port in services:
        proto = proto.lower()
        if proto not in {"tcp","udp"} or not isinstance(port,int) or not 1 <= port <= 65535:
            raise ValueError("invalid service")
        if asset not in expected:
            unknown.add(asset)
        elif (proto,port) not in expected[asset]:
            unexpected.add((asset,proto,port))
    return sorted(unexpected), sorted(unknown)

class PolicyTests(unittest.TestCase):
    def test_unexpected(self):
        self.assertEqual(policy_review([("web","TCP",443),("web","tcp",22)],{"web":[("tcp",443)]}),([("web","tcp",22)],[]))
    def test_unknown(self):
        self.assertEqual(policy_review([("other","udp",53)],{}),([],["other"]))
    def test_duplicates(self):
        self.assertEqual(policy_review([("web","tcp",80)]*2,{"web":[]}),([("web","tcp",80)],[]))
    def test_invalid(self):
        with self.assertRaises(ValueError):
            policy_review([("x","tcp",0)],{})

if __name__ == "__main__":
    unittest.main()
