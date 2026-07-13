import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_ueq(self):
        node = TextNode("This is a text node", TextType.TEXT)
        node2 = TextNode("This is a bold text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_defurl(self):
        node = TextNode("Url is blank", TextType.TEXT)
        self.assertEqual(node.url, None)

    def test_url(self):
        node = TextNode("Url is not blank", TextType.TEXT, url="https://www.google.com")
        self.assertEqual(node.url, "https://www.google.com")

    def test_repr(self):
        node = TextNode("Hello, world!", TextType.TEXT)
        self.assertEqual(repr(node), "TextNode(Hello, world!, text, None)")


if __name__ == "__main__":
    unittest.main()