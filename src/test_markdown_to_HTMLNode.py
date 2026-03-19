import unittest

from markdown_to_HTMLNode import *

class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
        "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
        "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )
import unittest

from markdown_to_HTMLNode import *


class TestMarkdownToHTMLNode(unittest.TestCase):

    # ------------------------------------------------------------------ #
    # Paragraphs                                                           #
    # ------------------------------------------------------------------ #

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_paragraph_plain(self):
        md = "Just a plain paragraph with no markdown."
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><p>Just a plain paragraph with no markdown.</p></div>")

    def test_paragraph_multiline_joins_with_space(self):
        md = "line one\nline two\nline three"
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><p>line one line two line three</p></div>")

    def test_paragraph_with_link(self):
        md = "Check out [this site](https://example.com) for more."
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            '<div><p>Check out <a href="https://example.com">this site</a> for more.</p></div>',
        )

    def test_paragraph_with_image(self):
        md = "Here is an image: ![a cat](https://cats.com/cat.png)"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            '<div><p>Here is an image: <img src="https://cats.com/cat.png" alt="a cat"></img></p></div>',
        )
        

    # ------------------------------------------------------------------ #
    # Headings                                                             #
    # ------------------------------------------------------------------ #

    def test_heading_h1(self):
        md = "# Hello"
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><h1>Hello</h1></div>")

    def test_heading_h2(self):
        md = "## Hello"
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><h2>Hello</h2></div>")

    def test_heading_h6(self):
        md = "###### Deep heading"
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><h6>Deep heading</h6></div>")

    def test_heading_with_bold(self):
        md = "## A **bold** heading"
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><h2>A <b>bold</b> heading</h2></div>")

    def test_heading_with_italic(self):
        md = "### A _italic_ heading"
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><h3>A <i>italic</i> heading</h3></div>")

    # ------------------------------------------------------------------ #
    # Code blocks                                                          #
    # ------------------------------------------------------------------ #

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_codeblock_no_inline_parsing(self):
        # Asterisks, underscores and backticks inside code must be literal
        md = "```\n**not bold** and _not italic_ and `not code`\n```"
        html = markdown_to_html_node(md).to_html()
        self.assertIn("**not bold**", html)
        self.assertIn("_not italic_", html)
        self.assertNotIn("<b>", html)
        self.assertNotIn("<i>", html)

    def test_codeblock_single_line(self):
        md = "```\nprint('hello')\n```"
        node = markdown_to_html_node(md)
        self.assertIn("<pre><code>", node.to_html())
        self.assertIn("print('hello')", node.to_html())

    # ------------------------------------------------------------------ #
    # Blockquotes                                                          #
    # ------------------------------------------------------------------ #

    def test_quote(self):
        md = "> This is a quote"
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><blockquote>This is a quote</blockquote></div>")

    def test_quote_multiline(self):
        md = "> line one\n> line two"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><blockquote>line one\nline two</blockquote></div>",
        )

    def test_quote_with_bold(self):
        md = "> A **bold** quote"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><blockquote>A <b>bold</b> quote</blockquote></div>",
        )

    # ------------------------------------------------------------------ #
    # Unordered lists                                                      #
    # ------------------------------------------------------------------ #

    def test_unordered_list(self):
        md = "- item one\n- item two\n- item three"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ul><li>item one</li><li>item two</li><li>item three</li></ul></div>",
        )

    def test_unordered_list_with_inline(self):
        md = "- **bold** item\n- _italic_ item\n- `code` item"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ul><li><b>bold</b> item</li><li><i>italic</i> item</li><li><code>code</code> item</li></ul></div>",
        )

    def test_unordered_list_single_item(self):
        md = "- only item"
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><ul><li>only item</li></ul></div>")

    # ------------------------------------------------------------------ #
    # Ordered lists                                                        #
    # ------------------------------------------------------------------ #

    def test_ordered_list(self):
        md = "1. first\n2. second\n3. third"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ol><li>first</li><li>second</li><li>third</li></ol></div>",
        )

    def test_ordered_list_with_inline(self):
        md = "1. **bold** item\n2. _italic_ item"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ol><li><b>bold</b> item</li><li><i>italic</i> item</li></ol></div>",
        )

    def test_ordered_list_single_item(self):
        md = "1. only item"
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><ol><li>only item</li></ol></div>")

    # ------------------------------------------------------------------ #
    # Multiple mixed blocks                                                #
    # ------------------------------------------------------------------ #

    def test_mixed_blocks(self):
        md = """# Title

A paragraph here.

- item a
- item b"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><h1>Title</h1><p>A paragraph here.</p><ul><li>item a</li><li>item b</li></ul></div>",
        )

    def test_always_returns_div_root(self):
        md = "Just one paragraph."
        node = markdown_to_html_node(md)
        self.assertEqual(node.tag, "div")

    def test_multiple_blank_lines_between_blocks_ignored(self):
        md = "first paragraph\n\n\n\nsecond paragraph"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><p>first paragraph</p><p>second paragraph</p></div>",
        )


if __name__ == "__main__":
    unittest.main()