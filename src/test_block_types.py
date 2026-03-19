import unittest

from block_types import BlockType, block_to_block_type

class TestBlockTypes(unittest.TestCase):
    def test_block_to_block_type(self):
        self.assertEqual(block_to_block_type("# Heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("```\nCode block\n```"), BlockType.CODE)
        self.assertEqual(block_to_block_type("> Quote"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("- Unordered list item"), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_block_type("1. Ordered list item"), BlockType.ORDERED_LIST)
        self.assertEqual(block_to_block_type("This is a paragraph."), BlockType.PARAGRAPH)

    def test_block_to_block_type_mixed_ordered_list(self):
        block = "1. First item\n2. Second item\n3. Third item\n4. Not an ordered list item"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_block_to_block_type_mixed_ordered_list_valid(self):
        block = "1. First item\n2. Second item\n3. Third item\n4. Fourth item"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_block_to_block_type_empty(self):
        self.assertEqual(block_to_block_type(""), BlockType.PARAGRAPH)

    def test_block_to_block_type_whitespace(self):
        self.assertEqual(block_to_block_type("   "), BlockType.PARAGRAPH)

    def test_block_to_block_type_code_block_with_language(self):
        self.assertEqual(block_to_block_type("```python\nprint('Hello, world!')\n```"), BlockType.CODE)

    def test_block_to_block_type_quote_with_newline(self):
        self.assertEqual(block_to_block_type("> Quote with\nmultiple lines"), BlockType.PARAGRAPH)  

    def test_block_to_block_type_unordered_list_with_newline(self):
        self.assertEqual(block_to_block_type("- Item 1\n- Item 2\n- Item 3"), BlockType.UNORDERED_LIST)
    
    def test_block_to_block_type_ordered_list_with_newline(self):
        block = "1. Item 1\n2. Item 2\n3. Item 3"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_block_to_block_type_ordered_list_with_mixed_items(self):
        block = "1. Item 1\n2. Item 2\n3. Item 3\n4. Not an ordered list item"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_block_to_block_type_paragraph_with_newlines(self):
        self.assertEqual(block_to_block_type("This is a paragraph\nwith multiple lines."), BlockType.PARAGRAPH)

    def test_block_to_block_type_paragraph_with_mixed_content(self):
        block = "This is a paragraph\n# Heading\n> Quote\n- Unordered list item\n1. Ordered list item"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_block_to_block_type_code_block_with_mixed_content(self):
        block = "```\nThis is a code block\nwith multiple lines\nand some # Heading\n> Quote\n- Unordered list item\n1. Ordered list item\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_block_to_block_type_quote_with_mixed_content(self):
        block = "> This is a quote\nwith multiple lines\nand some # Heading\n- Unordered list item\n1. Ordered list item"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

if __name__ == "__main__":
    unittest.main()
