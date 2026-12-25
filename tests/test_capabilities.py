import unittest
from scripts.capabilities import resolve

class ResolutionTests(unittest.TestCase):
    def test_dedup(self):
        self.assertEqual(resolve([{"id":"a"}], ["a","a"]), [{"id":"a"}])
    def test_unknown(self):
        with self.assertRaises(ValueError):
            resolve([], ["a"])
    def test_duplicate_catalog(self):
        with self.assertRaises(ValueError):
            resolve([{"id":"a"},{"id":"a"}], ["a"])
    def test_overlap(self):
        with self.assertRaises(ValueError):
            resolve([{"id":"context-mode"},{"id":"rtk"}], ["context-mode","rtk"])

    def test_transitive(self):
        entries = [{"id":"a","requires":["b"]},{"id":"b","requires":["c"]},{"id":"c"}]
        self.assertEqual([e["id"] for e in resolve(entries,["a","b"])], ["c","b","a"])
    def test_cycle(self):
        with self.assertRaises(ValueError):
            resolve([{"id":"a","requires":["b"]},{"id":"b","requires":["a"]}],["a"])
    def test_missing_dependency(self):
        with self.assertRaises(ValueError):
            resolve([{"id":"a","requires":["b"]}],["a"])
    def test_declared_conflict(self):
        with self.assertRaises(ValueError):
            resolve([{"id":"a","conflicts":["b"]},{"id":"b"}],["b","a"])
