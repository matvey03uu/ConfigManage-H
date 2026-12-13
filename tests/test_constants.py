import unittest

from src.constants import ConstantProcessor


class TestConstantProcessor(unittest.TestCase):

    def set_up(self):
        self.processor = ConstantProcessor()

    def test_resolve_constant(self):
        self.set_up()
        statements = [
            ("constant", "port", 8080),
            {"server": "localhost", "port": ("reference", "port")},
        ]

        result = self.processor.process(statements)

        self.assertEqual(
            result,
            [{"server": "localhost", "port": 8080}],
        )

    def test_resolve_nested_constant(self):
        self.set_up()
        statements = [
            ("constant", "address", "127.0.0.1"),
            {
                "server": {
                    "network": {
                        "address": ("reference", "address"),
                    }
                }
            },
        ]

        result = self.processor.process(statements)

        self.assertEqual(
            result,
            [{"server": {"network": {"address": "127.0.0.1"}}}],
        )

    def test_unknown_constant(self):
        self.set_up()
        statements = [
            {"port": ("reference", "unknown")},
        ]

        with self.assertRaisesRegex(ValueError, "Unknown constant"):
            self.processor.process(statements)

    def test_duplicate_constant(self):
        self.set_up()
        statements = [
            ("constant", "port", 8080),
            ("constant", "port", 9090),
        ]

        with self.assertRaisesRegex(ValueError, "already declared"):
            self.processor.process(statements)

    def test_constant_used_before_declaration(self):
        self.set_up()
        statements = [
            {"port": ("reference", "port")},
            ("constant", "port", 8080),
        ]

        with self.assertRaisesRegex(ValueError, "Unknown constant"):
            self.processor.process(statements)


if __name__ == "__main__":
    unittest.main()
