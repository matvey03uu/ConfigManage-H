import unittest
from lark.exceptions import UnexpectedInput

from src.parser import create_parser


class TestParser(unittest.TestCase):

    def setUp(self):
        self.parser = create_parser()

    def test_parse_number(self):
        tree = self.parser.parse("([value: 123])")
        self.assertIsNotNone(tree)

    def test_parse_negative_number(self):
        tree = self.parser.parse("([value: -123])")
        self.assertIsNotNone(tree)

    def test_parse_string(self):
        tree = self.parser.parse("([name: 'server'])")
        self.assertIsNotNone(tree)

    def test_parse_dictionary(self):
        tree = self.parser.parse(
            "([server: ([host: 'localhost'])])"
        )
        self.assertIsNotNone(tree)

    def test_parse_constant_declaration(self):
        tree = self.parser.parse("var port := 8080")
        self.assertIsNotNone(tree)

    def test_parse_constant_reference(self):
        tree = self.parser.parse("([port: !{port}])")
        self.assertIsNotNone(tree)

    def test_parse_comment(self):
        tree = self.parser.parse(
            "# configuration\n([port: 8080])"
        )
        self.assertIsNotNone(tree)

    def test_parse_invalid_syntax(self):
        with self.assertRaises(UnexpectedInput):
            self.parser.parse("([port 8080])")


if __name__ == "__main__":
    unittest.main()
