import json
import unittest
from scripts.environment_lock import snapshot

class SnapshotTests(unittest.TestCase):
    def test_determinism_and_drift(self):
        raw = b'{"entries":[{"id":"a","observed_version":"1"}]}'
        first = snapshot(raw, ["a","a"])
        self.assertEqual(first, snapshot(raw, ["a"]))
        self.assertNotEqual(first, snapshot(raw.replace(b'"1"',b'"2"'), ["a"]))
        self.assertEqual(first["installed_environment"], "unverified")

    def test_unknown(self):
        with self.assertRaises(ValueError):
            snapshot(b'{"entries":[]}', ["missing"])
