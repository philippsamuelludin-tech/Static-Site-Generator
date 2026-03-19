import unittest

from extract_title import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_extract_title_with_title(self):
        md = """# This is the title
This is the content of the markdown file."""
        title = extract_title(md)
        self.assertEqual(title, "This is the title")

    def test_extract_title_without_title(self):
        md = """This is the content of the markdown file without a title."""
        title = extract_title(md)
        self.assertIsNone(title)

    def test_extract_title_with_multiple_headers(self):
        md = """# This is the title
## This is a subtitle
This is the content of the markdown file."""
        title = extract_title(md)
        self.assertEqual(title, "This is the title")

    def test_extract_title_with_leading_whitespace(self):
        md = """   # This is the title with leading whitespace
This is the content of the markdown file."""
        title = extract_title(md)
        self.assertIsNone(title, "This is the title with leading whitespace")


if __name__ == '__main__':
    unittest.main()