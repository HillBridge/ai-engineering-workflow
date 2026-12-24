import unittest

from items import distinct


class ImportTest(unittest.TestCase):
    def test_order(self):
        self.assertEqual(distinct([" B ", "a", "B", "", "b"]), ["B", "a", "b"])

    def test_blank(self):
        self.assertEqual(distinct(["", "  "]), [])
        self.assertEqual(distinct([]), [])
