import unittest

from textnode import TextNode, TextType, text_node_to_html_node, text_to_textnodes



class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_url(self):
        node = TextNode("This is a text node", TextType.ITALIC, "www.123.com")
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_texttype(self):
        node = TextNode("This is a text node", TextType.CODE, "www.123.com")
        node2 = TextNode("This is a text node", TextType.IMAGE, "www.123.com")
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("This is a text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a text node")

    def test_italic(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is a text node")
    
    def test_code(self):
        node = TextNode("This is a text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a text node")
    
    def test_link(self):
        node = TextNode("This is a text node", TextType.LINK, "www.123.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a text node")
        self.assertEqual(html_node.props, {"href": "www.123.com"})
    
    # test_textnode.py
    def test_image(self):
        node = TextNode("This is a text node", TextType.IMAGE, "www.123.com/image.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")  # was None
        self.assertEqual(html_node.props, {"src": "www.123.com/image.png", "alt": "This is a text node"})
    
    def test_repr(self):
        node = TextNode("This is a text node", TextType.LINK, "www.123.com")
        repr_str = repr(node)
        self.assertIn("TextNode(This is a text node, link, www.123.com)", repr_str)
    
    def test_repr_no_url(self):
        node = TextNode("This is a text node", TextType.BOLD)
        repr_str = repr(node)
        self.assertIn("TextNode(This is a text node, **bold**, None)", repr_str)
    
    def test_repr_image(self):
        node = TextNode("This is a text node", TextType.IMAGE, "www.123.com/image.png")
        repr_str = repr(node)
        self.assertIn("TextNode(This is a text node, image, www.123.com/image.png)", repr_str)
    
    def test_eq_different_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        node2 = TextNode("This is a different text node", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_eq_different_texttype(self):
        node = TextNode("This is a text node", TextType.TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)
    
    def text_to_textnodes(self):
        text = "This is **bold** and _italic_ and `code` and ![alt text](www.123.com/image.png) and [link text](www.123.com)"
        nodes = text_to_textnodes(text)
        expected_nodes = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" and ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" and ", TextType.TEXT),
            TextNode("alt text", TextType.IMAGE, "www.123.com/image.png"),
            TextNode(" and ", TextType.TEXT),
            TextNode("link text", TextType.LINK, "www.123.com")
        ]
        self.assertEqual(nodes, expected_nodes)

    def test_text_to_textnodes_no_markdown(self):
        text = "This is a text node with no markdown"
        nodes = text_to_textnodes(text)
        expected_nodes = [TextNode("This is a text node with no markdown", TextType.TEXT)]
        self.assertEqual(nodes, expected_nodes)

    def test_text_to_textnodes_only_markdown(self):
        text = "**bold** _italic_ `code` ![alt text](www.123.com/image.png) [link text](www.123.com)"
        nodes = text_to_textnodes(text)
        expected_nodes = [
            TextNode("bold", TextType.BOLD),
            TextNode(" ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" ", TextType.TEXT),
            TextNode("alt text", TextType.IMAGE, "www.123.com/image.png"),
            TextNode(" ", TextType.TEXT),
            TextNode("link text", TextType.LINK, "www.123.com")
        ]
        self.assertEqual(nodes, expected_nodes)

    def test_text_to_textnodes_nested_markdown(self):
        text = "This is **bold and _italic_** and `code`"
        nodes = text_to_textnodes(text)
        expected_nodes = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold and _italic_", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("code", TextType.CODE)
        ]
        self.assertEqual(nodes, expected_nodes)

    def test_text_to_textnodes_overlapping_markdown(self):
        text = "This is **bold and _italic_** and `code`"
        nodes = text_to_textnodes(text)
        expected_nodes = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold and _italic_", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("code", TextType.CODE)
        ]
        self.assertEqual(nodes, expected_nodes)

    def test_text_to_textnodes_markdown_at_edges(self):
        text = "**bold** and _italic_ and `code`"
        nodes = text_to_textnodes(text)
        expected_nodes = [
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" and ", TextType.TEXT),
            TextNode("code", TextType.CODE)
        ]
        self.assertEqual(nodes, expected_nodes)
    
    def test_text_to_textnodes_multiple_markdown(self):
        text = "This is **bold** and **another bold** and _italic_ and `code`"
        nodes = text_to_textnodes(text)
        expected_nodes = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("another bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" and ", TextType.TEXT),
            TextNode("code", TextType.CODE)
        ]
        self.assertEqual(nodes, expected_nodes)

    def test_text_to_textnodes_adjacent_markdown(self):
        text = "This is **bold****another bold** and _italic_ and `code`"
        nodes = text_to_textnodes(text)
        expected_nodes = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode("another bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" and ", TextType.TEXT),
            TextNode("code", TextType.CODE)
        ]
        self.assertEqual(nodes, expected_nodes)


 

if __name__ == "__main__":  
    unittest.main()