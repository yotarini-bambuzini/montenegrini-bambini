import unittest

from main import normalize_isbn13


class IsbnTests(unittest.TestCase):
    def test_isbn10_to_isbn13(self):
        self.assertEqual(normalize_isbn13("9898138114"), "9789898138118")

    def test_isbn13_with_hyphens(self):
        self.assertEqual(normalize_isbn13("978-989-813-811-8"), "9789898138118")

    def test_invalid_isbn(self):
        with self.assertRaises(ValueError):
            normalize_isbn13("9898138115")


if __name__ == "__main__":
    unittest.main()
