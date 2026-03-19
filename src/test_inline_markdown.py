import unittest

from inline_markdown import *

class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        text = "This is an image: ![alt text](www.example.com/image.png)"
        images = extract_markdown_images(text)
        self.assertEqual(len(images), 1)
        self.assertEqual(images[0], ("alt text", "www.example.com/image.png"))

    def test_extract_markdown_links(self):
        text = "This is a link: [anchor text](www.example.com)"
        links = extract_markdown_links(text)
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0], ("anchor text", "www.example.com"))

    def test_extract_markdown_links_no_image(self):
        text = "This is a link: [anchor text](www.example.com) and this is an image: ![alt text](www.example.com/image.png)"
        links = extract_markdown_links(text)
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0], ("anchor text", "www.example.com"))

    def test_extract_markdown_images_no_link(self):
        text = "This is a link: [anchor text](www.example.com) and this is an image: ![alt text](www.example.com/image.png)"
        images = extract_markdown_images(text)
        self.assertEqual(len(images), 1)
        self.assertEqual(images[0], ("alt text", "www.example.com/image.png"))

    def test_extract_markdown_links_no_links(self):
        text = "This is an image: ![alt text](www.example.com/image.png)"
        links = extract_markdown_links(text)
        self.assertEqual(len(links), 0)

    def test_extract_markdown_images_no_images(self):
        text = "This is a link: [anchor text](www.example.com)"
        images = extract_markdown_images(text)
        self.assertEqual(len(images), 0)

    def test_extract_markdown_links_multiple(self):
        text = "This is a link: [anchor text](www.example.com) and another link: [another anchor](www.another.com)"
        links = extract_markdown_links(text)
        self.assertEqual(len(links), 2)
        self.assertEqual(links[0], ("anchor text", "www.example.com"))
        self.assertEqual(links[1], ("another anchor", "www.another.com"))

    def test_extract_markdown_images_multiple(self):
        text = "This is an image: ![alt text](www.example.com/image.png) and another image: ![another alt](www.another.com/image.png)"
        images = extract_markdown_images(text)
        self.assertEqual(len(images), 2)
        self.assertEqual(images[0], ("alt text", "www.example.com/image.png"))
        self.assertEqual(images[1], ("another alt", "www.another.com/image.png"))

    def test_extract_markdown_links_no_anchor(self):
        text = "This is a link: [](www.example.com)"
        links = extract_markdown_links(text)
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0], ("", "www.example.com"))

    def test_extract_markdown_images_no_alt(self):
        text = "This is an image: ![](www.example.com/image.png)"
        images = extract_markdown_images(text)
        self.assertEqual(len(images), 1)
        self.assertEqual(images[0], ("", "www.example.com/image.png"))

    def split_nodes_images_no_images(self):
        node = TextNode("This is a text node", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_images(old_nodes)
        expected_nodes = [node]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_images_with_images(self):
        node = TextNode("This is a text node with an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_images(old_nodes)
        expected_nodes = [
            TextNode("This is a text node with an image: ", TextType.TEXT),
            TextNode("alt text", TextType.IMAGE, "www.example.com/image.png")
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_links_no_links(self):
        node = TextNode("This is a text node", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_links(old_nodes)
        expected_nodes = [node]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_links_with_links(self):
        node = TextNode("This is a text node with a link: [anchor text](www.example.com)", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_links(old_nodes)
        expected_nodes = [
            TextNode("This is a text node with a link: ", TextType.TEXT),
            TextNode("anchor text", TextType.LINK, "www.example.com")
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_links_with_image_and_link(self):
        node = TextNode("This is a text node with a link: [anchor text](www.example.com) and an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_links(old_nodes)
        expected_nodes = [
            TextNode("This is a text node with a link: ", TextType.TEXT),
            TextNode("anchor text", TextType.LINK, "www.example.com"),
            TextNode(" and an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_images_with_image_and_link(self):
        node = TextNode("This is a text node with a link: [anchor text](www.example.com) and an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_images(old_nodes)
        expected_nodes = [
            TextNode("This is a text node with a link: [anchor text](www.example.com) and an image: ", TextType.TEXT),
            TextNode("alt text", TextType.IMAGE, "www.example.com/image.png")
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_links_with_multiple_links(self):
        node = TextNode("This is a text node with a link: [anchor text](www.example.com) and another link: [another anchor](www.another.com)", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_links(old_nodes)
        expected_nodes = [
            TextNode("This is a text node with a link: ", TextType.TEXT),
            TextNode("anchor text", TextType.LINK, "www.example.com"),
            TextNode(" and another link: ", TextType.TEXT),
            TextNode("another anchor", TextType.LINK, "www.another.com")
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_images_with_multiple_images(self):
        node = TextNode("This is a text node with an image: ![alt text](www.example.com/image.png) and another image: ![another alt](www.another.com/image.png)", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_images(old_nodes)
        expected_nodes = [
            TextNode("This is a text node with an image: ", TextType.TEXT),
            TextNode("alt text", TextType.IMAGE, "www.example.com/image.png"),
            TextNode(" and another image: ", TextType.TEXT),
            TextNode("another alt", TextType.IMAGE, "www.another.com/image.png")
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_links_with_link_and_image(self):
        node = TextNode("This is a text node with a link: [anchor text](www.example.com) and an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_links(old_nodes)
        expected_nodes = [
            TextNode("This is a text node with a link: ", TextType.TEXT),
            TextNode("anchor text", TextType.LINK, "www.example.com"),
            TextNode(" and an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_images_with_link_and_image(self):
        node = TextNode("This is a text node with a link: [anchor text](www.example.com) and an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_images(old_nodes)
        expected_nodes = [
            TextNode("This is a text node with a link: [anchor text](www.example.com) and an image: ", TextType.TEXT),
            TextNode("alt text", TextType.IMAGE, "www.example.com/image.png")
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_links_with_multiple_links_and_images(self):
        node = TextNode("This is a text node with a link: [anchor text](www.example.com) and another link: [another anchor](www.another.com) and an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_links(old_nodes)
        expected_nodes = [
            TextNode("This is a text node with a link: ", TextType.TEXT),
            TextNode("anchor text", TextType.LINK, "www.example.com"),
            TextNode(" and another link: ", TextType.TEXT),
            TextNode("another anchor", TextType.LINK, "www.another.com"),
            TextNode(" and an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_images_with_multiple_links_and_images(self):
        node = TextNode("This is a text node with a link: [anchor text](www.example.com) and another link: [another anchor](www.another.com) and an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_images(old_nodes)
        expected_nodes = [
            TextNode("This is a text node with a link: [anchor text](www.example.com) and another link: [another anchor](www.another.com) and an image: ", TextType.TEXT),
            TextNode("alt text", TextType.IMAGE, "www.example.com/image.png")
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def split_nodes_links_with_link_and_image_and_multiple_links_and_images(self):
        node = TextNode("This is a text node with a link: [anchor text](www.example.com) and another link: [another anchor](www.another.com) and an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        old_nodes = [node]
        new_nodes = split_nodes_links(old_nodes)
        expected_nodes = [
            TextNode("This is a text node with a link: ", TextType.TEXT),
            TextNode("anchor text", TextType.LINK, "www.example.com"),
            TextNode(" and another link: ", TextType.TEXT),
            TextNode("another anchor", TextType.LINK, "www.another.com"),
            TextNode(" and an image: ![alt text](www.example.com/image.png)", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)



    def test_split_nodes_delimiter_no_split(self):
        node = TextNode("This is a text node", TextType.BOLD)
        old_nodes = [node]
        new_nodes = split_nodes_delimiter(old_nodes, "-", TextType.BOLD)
        expected_nodes = [node]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_nodes_delimiter_different_texttype(self):
        node = TextNode("This is a text node", TextType.BOLD)
        old_nodes = [node]
        new_nodes = split_nodes_delimiter(old_nodes, " ", TextType.ITALIC)
        expected_nodes = [node]
        self.assertEqual(new_nodes, expected_nodes)



    def test_split_nodes_delimiter_no_nodes(self):
        old_nodes = []
        new_nodes = split_nodes_delimiter(old_nodes, " ", TextType.BOLD)
        expected_nodes = []
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_nodes_delimiter_all_different_texttype(self):
        node = TextNode("This is a text node", TextType.BOLD)
        old_nodes = [node]
        new_nodes = split_nodes_delimiter(old_nodes, " ", TextType.ITALIC)
        expected_nodes = [node]
        self.assertEqual(new_nodes, expected_nodes)


if __name__ == "__main__":  
    unittest.main()