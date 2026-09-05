import unittest
from title_extracter import extract_titles


class TestTitleExtractor(unittest.TestCase):
    def test_extract_titles(self):
        node = extract_titles("# Hello")
        self.assertEqual(node, "Hello")

    def test_extract_titles2(self):
        node = extract_titles("# Hello ##")
        self.assertEqual(node, "Hello ##")

    def test_extract_titles_h2(self):
        with self.assertRaises(TypeError):
            node = extract_titles("## Hello")

    def test_extract_titles_char(self):
        with self.assertRaises(TypeError):
            node = extract_titles("Hello #")


if __name__ == "__main__":
    unittest.main()