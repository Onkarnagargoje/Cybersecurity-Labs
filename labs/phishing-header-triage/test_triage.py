import unittest
from triage import triage

class Tests(unittest.TestCase):
    def test_mismatch(self):
        result = triage(b"From: test@vendor.example\nReply-To: x@other.example\n\nExample")
        self.assertIn("Reply-To domain differs from From", result["indicators"])
    def test_same(self):
        self.assertEqual(triage(b"From: test@vendor.example\nReply-To: a@vendor.example\n\n")["disposition"], "no basic indicator")
    def test_missing_sender(self):
        self.assertIn("Missing or invalid From address", triage(b"Subject: test\n\n")["indicators"])
    def test_case_normalization(self):
        self.assertEqual(triage(b"From: test@VENDOR.example\nReply-To: a@vendor.example\n\n")["indicators"], [])
    def test_return_path(self):
        self.assertIn("Return-Path domain differs from From", triage(b"From: x@a.example\nReturn-Path: <x@b.example>\n\n")["indicators"])

if __name__ == "__main__":
    unittest.main()
