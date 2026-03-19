import unittest
from src.htmlnode import HTMLNode, LeafNode, ParentNode
class TestHTMLNode(unittest.TestCase):
    def test_init(self):
        node = HTMLNode("div", "Hello World", None, {"class": "container"})
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "Hello World")
        self.assertEqual(node.children, None)
        self.assertEqual(node.props, {"class": "container"})

    def test_props_to_html(self):
        node = HTMLNode("div", "Hello World", None, {"class": "container", "id": "main"})
        props_str = node.props_to_html()
        self.assertIn(' class="container"', props_str)
        self.assertIn(' id="main"', props_str)

    def test_repr(self):
        node = HTMLNode("div", "Hello World", None, {"class": "container"})
        repr_str = repr(node)
        self.assertIn("HTMLNode(div, Hello World, None, {'class': 'container'})", repr_str)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_div(self):
        node = LeafNode("div", "This is a div", {"class": "container"})
        self.assertEqual(node.to_html(), '<div class="container">This is a div</div>')
    
    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "This is just text")
        self.assertEqual(node.to_html(), "This is just text")

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
    
    def test_to_html_with_props(self):
        child_node = LeafNode("span", "child", {"class": "child-class"})
        parent_node = ParentNode("div", [child_node], {"id": "parent-id"})
        self.assertEqual(
            parent_node.to_html(),
            '<div id="parent-id"><span class="child-class">child</span></div>',
        )
    
    def test_repr_leaf(self):
        node = LeafNode("p", "Hello, world!", {"class": "text"})
        repr_str = repr(node)
        self.assertIn("LeafNode(p, Hello, world!, {'class': 'text'})", repr_str)

    def test_repr_parent(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node], {"id": "parent-id"})
        repr_str = repr(parent_node)
        self.assertIn(
            "ParentNode(div, [LeafNode(span, child, None)], {'id': 'parent-id'})",
            repr_str,
        )
    
    def test_leaf_to_html_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_parent_to_html_no_tag(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode(None, [child_node])
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_parent_to_html_no_children(self):
        parent_node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent_node.to_html()
        
    def test_parent_to_html_empty_children(self):
        parent_node = ParentNode("div", [])
        self.assertEqual(parent_node.to_html(), "<div></div>")

    def test_parent_to_html_multiple_children(self):
        child_node1 = LeafNode("span", "child1")
        child_node2 = LeafNode("span", "child2")
        parent_node = ParentNode("div", [child_node1, child_node2])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span>child1</span><span>child2</span></div>",
        )

    def test_parent_to_html_nested_children(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
    
    def test_parent_to_html_with_props(self):
        child_node = LeafNode("span", "child", {"class": "child-class"})
        parent_node = ParentNode("div", [child_node], {"id": "parent-id"})
        self.assertEqual(
            parent_node.to_html(),
            '<div id="parent-id"><span class="child-class">child</span></div>',
        )
    
    def test_parent_to_html_with_empty_props(self):
        child_node = LeafNode("span", "child", {})
        parent_node = ParentNode("div", [child_node], {})
        self.assertEqual(
            parent_node.to_html(),
            "<div><span>child</span></div>",
        )

    def test_parent_to_html_with_none_props(self):
        child_node = LeafNode("span", "child", None)
        parent_node = ParentNode("div", [child_node], None)
        self.assertEqual(
            parent_node.to_html(),
            "<div><span>child</span></div>",
        )

    def test_leaf_to_html_with_props(self):
        node = LeafNode("p", "Hello, world!", {"class": "text"})
        self.assertEqual(node.to_html(), '<p class="text">Hello, world!</p>')

    def test_leaf_to_html_with_empty_props(self):
        node = LeafNode("p", "Hello, world!", {})
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_with_none_props(self):
        node = LeafNode("p", "Hello, world!", None)
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
     
    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "This is just text", {"class": "text"})
        self.assertEqual(node.to_html(), "This is just text")
    
    def test_leaf_to_html_no_tag_with_props(self):
        node = LeafNode(None, "This is just text", {"class": "text"})
        self.assertEqual(node.to_html(), "This is just text")

    def test_leaf_to_html_no_value_with_props(self):
        node = LeafNode("p", None, {"class": "text"})
        with self.assertRaises(ValueError):
            node.to_html()
    
    def test_parent_to_html_no_tag_with_props(self):
        child_node = LeafNode("span", "child", {"class": "child-class"})
        parent_node = ParentNode(None, [child_node], {"id": "parent-id"})
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_parent_to_html_no_children_with_props(self):
        parent_node = ParentNode("div", None, {"id": "parent-id"})
        with self.assertRaises(ValueError):
            parent_node.to_html()

if __name__ == "__main__":
    unittest.main()