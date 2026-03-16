import unittest

from textnode import TextNode, TextType, text_node_to_html_node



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
    
    def test_image(self):
        node = TextNode("This is a text node", TextType.IMAGE, "www.123.com/image.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, None)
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



if __name__ == "__main__":
    unittest.main()