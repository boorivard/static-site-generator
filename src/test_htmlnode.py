import unittest

from htmlnode import HTMLNode


class TestHtmlNode(unittest.TestCase):
    def test_default(self):
        node = HTMLNode()
        node2 = HTMLNode(None, None, None, None)
        self.assertEqual(repr(node), repr(node2))

    def test_propstohtml(self):
        test_dict = {
            "href": "https://www.google.com",
            "target": "_blank",
        }
        node = HTMLNode(props=test_dict)
        test_string = node.props_to_html()
        correct_String = ' href="https://www.google.com" target="_blank"'
        self.assertEqual(test_string, correct_String)
    
    def test_propstohtmlempty(self):
        node = HTMLNode()
        self.assertEqual(node.props_to_html(), "")
    
    def test_repr(self):
        node = HTMLNode(tag="p", value="Hello, world!", props={"class": "text"})
        self.assertEqual(repr(node), 'HTMLNode(tag: p, value: Hello, world!, children: None, props: class="text")')

    def test_multiple_props(self):
        node = HTMLNode(tag="a", value="Click me!", props={"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com" target="_blank"')

    def test_children(self):
        child = HTMLNode(tag="span", value="Hello")
        node = HTMLNode(tag="p", children=[child])
        self.assertEqual(node.children, [child])

if __name__ == "__main__":
    unittest.main()