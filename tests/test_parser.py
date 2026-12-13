import unittest

from lark.exceptions import UnexpectedInput

from src.parser import create_parser


class TestParser(unittest.TestCase):

    def set_up(self):
        self.parser = create_parser()

    def test_parse_number(self):
        self.set_up()
        tree = self.parser.parse("([value: 123])")
        self.assertIsNotNone(tree)

    def test_parse_negative_number(self):
        self.set_up()
        tree = self.parser.parse("([value: -123])")
        self.assertIsNotNone(tree)

    def test_parse_string(self):
        self.set_up()
        tree = self.parser.parse("([name: 'server'])")
        self.assertIsNotNone(tree)

    def test_parse_dictionary(self):
        self.set_up()
        tree = self.parser.parse(
            "([server: ([host: 'localhost'])])"
        )
        self.assertIsNotNone(tree)

    def test_parse_constant_declaration(self):
        self.set_up()
        tree = self.parser.parse("var port := 8080")
        self.assertIsNotNone(tree)

    def test_parse_constant_reference(self):
        self.set_up()
        tree = self.parser.parse("([port: !{port}])")
        self.assertIsNotNone(tree)

    def test_parse_comment(self):
        self.set_up()
        tree = self.parser.parse(
            "# configuration\n([port: 8080])"
        )
        self.assertIsNotNone(tree)

    def test_parse_invalid_syntax(self):
        self.set_up()
        with self.assertRaises(UnexpectedInput):
            self.parser.parse("([port 8080])")


if __name__ == "__main__":
    unittest.main()
