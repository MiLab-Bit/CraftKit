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
