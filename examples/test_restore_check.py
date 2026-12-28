import sqlite3
import unittest

from restore_check import compare, seed


class RestoreTests(unittest.TestCase):
    def setUp(self):
        self.source = sqlite3.connect(":memory:")
        self.addCleanup(self.source.close)
        self.copy = sqlite3.connect(":memory:")
        self.addCleanup(self.copy.close)
        seed(self.source)
        self.source.backup(self.copy)

    def test_clean_copy(self):
        self.assertEqual(compare(self.source, self.copy), (True, True))

    def test_missing_order(self):
        self.copy.execute("DELETE FROM orders WHERE id = 1")
        self.assertEqual(compare(self.source, self.copy), (False, False))

    def test_one_cent_change(self):
        self.copy.execute("UPDATE orders SET cents = cents + 1 WHERE id = 1")
        self.assertEqual(compare(self.source, self.copy), (True, False))

    def test_same_grand_total(self):
        self.copy.execute("UPDATE orders SET cents = 4250 - cents")
        self.assertEqual(compare(self.source, self.copy), (True, False))
