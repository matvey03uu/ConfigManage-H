import unittest

from lark.exceptions import UnexpectedInput

from src.constants import ConstantProcessor
from src.parser import create_parser


class TestErrors(unittest.TestCase):

    def set_up(self):
        self.parser = create_parser()

    def test_missing_colon(self):
        self.set_up()
        with self.assertRaises(UnexpectedInput):
            self.parser.parse("([port 8080])")

    def test_missing_closing_bracket(self):
        self.set_up()
        with self.assertRaises(UnexpectedInput):
            self.parser.parse("([port: 8080]")

    def test_unclosed_string(self):
        self.set_up()
        with self.assertRaises(UnexpectedInput):
            self.parser.parse("([server: 'localhost])")

    def test_unknown_constant(self):
        statements = [
            {"port": ("reference", "unknown")},
        ]

        with self.assertRaisesRegex(ValueError, "Unknown constant"):
            ConstantProcessor().process(statements)

    def test_duplicate_constant(self):
        statements = [
            ("constant", "port", 8080),
            ("constant", "port", 9090),
        ]

        with self.assertRaisesRegex(ValueError, "already declared"):
            ConstantProcessor().process(statements)


if __name__ == "__main__":
    unittest.main()
