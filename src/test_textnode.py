import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is some text node", TextType.BOLD)
        node2 = TextNode("This is some text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq(self):
        node = TextNode("This is some text node", TextType.LINK, "https://www.google.com")
        node2 = TextNode("This is some text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_eq_link(self):
        node = TextNode("This is some text node", TextType.LINK, "https://www.google.com")
        node2 = TextNode("This is some text node", TextType.LINK, "https://www.google.com")
        self.assertEqual(node, node2)

    def test_not_eq_link(self):
        node = TextNode("This is some text node", TextType.LINK, "https://www.google.com")
        node2 = TextNode("This is some text node", TextType.BOLD, "https://www.google.com")
        self.assertNotEqual(node, node2)

    def test_not_eq_type(self):
        node = TextNode("This is some text node", TextType.TEXT)
        node2 = TextNode("This is some text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_eq_text(self):
        node = TextNode("This is some text node", TextType.TEXT)
        node2 = TextNode("This is some text node", TextType.TEXT)
        self.assertEqual(node, node2)

    def test_not_eq_text(self):
        node = TextNode("This is some text node nooooooooooo", TextType.TEXT)
        node2 = TextNode("This is some text node", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_text_t(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_text_code(self):
        node = TextNode("This is a code node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code node")

    def test_text_link(self):
        node = TextNode("This is a link node", TextType.LINK, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link node")
        self.assertEqual(html_node.props, {"href": "https://www.google.com"})

    def test_text_image(self):
        node = TextNode("This is a image node", TextType.IMAGE, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "https://www.google.com", "alt": "This is a image node"})


if __name__ == "__main__":
    unittest.main()