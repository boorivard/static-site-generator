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


if __name__ == "__main__":
    unittest.main()