import unittest

from labels import normalize_label


class NormalizeLabelTests(unittest.TestCase):
    def test_internal_whitespace(self):
        self.assertEqual(normalize_label("  São\t  Paulo\n Centro  "), "São Paulo Centro")

    def test_accents_and_edges(self):
        self.assertEqual(normalize_label("  ação  "), "ação")

    def test_empty(self):
        self.assertEqual(normalize_label(" \t\n"), "")


if __name__ == "__main__":
    unittest.main()
