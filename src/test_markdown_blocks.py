import unittest

from markdown_blocks import markdown_to_blocks

class TestMarkdownBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
"This is **bolded** paragraph",
"This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
"- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_empty(self):
        md = ""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [])

    def test_markdown_to_blocks_only_newlines(self):
        md = "\n\n\n"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [])

    def test_markdown_to_blocks_no_newlines(self):
        md = "This is a single block of text without newlines."
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["This is a single block of text without newlines."])

    def test_markdown_to_blocks_multiple_newlines(self):
        md = "First block.\n\n\n\nSecond block.\n\n\nThird block."
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["First block.", "Second block.", "Third block."])

    def test_markdown_to_blocks_leading_trailing_newlines(self):
        md = "\n\nLeading and trailing newlines.\n\n"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["Leading and trailing newlines."])

if __name__ == "__main__":
    unittest.main()

    
        
