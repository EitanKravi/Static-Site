import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class Test_HTMLNode(unittest.TestCase):
    def test_props(self):
        node = HTMLNode("h1",
                        "good to see",
                        None,
                        {"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.props_to_html(),  ' href="https://www.google.com" target="_blank"')

    def test_props_not(self):
        node = HTMLNode("h1",
                        "good to see",
                        None,
                        {"type": "submit", "disabled": "True", "id": "btn-1"})
        self.assertEqual(node.props_to_html(), ' type="submit" disabled="True" id="btn-1"')

    def test_props_none(self):
        node = HTMLNode("p",
                        "good to see")
        self.assertEqual(node.props_to_html(), "")


class Test_LeafNode(unittest.TestCase):
    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")

    def test_leaf_to_html_link(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Click me!</a>')

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")


class Test_ParentNode(unittest.TestCase):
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

    def test_to_html_with_no_children(self):
        parent_node = ParentNode("div", [])
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_to_html_with_none_children(self):
        parent_node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent_node.to_html()


if __name__ == '__main__':
    unittest.main()
