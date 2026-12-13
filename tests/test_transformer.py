
import unittest

from src.parser import create_parser
from src.transformer import ConfigTransformer


class TestTransformer(unittest.TestCase):

    def set_up(self):
        self.parser = create_parser()
        self.transformer = ConfigTransformer()

    def transform(self, source):
        self.set_up()
        tree = self.parser.parse(source)
        return self.transformer.transform(tree)

    def test_transform_number(self):
        result = self.transform("([port: 8080])")

        self.assertEqual(result, [{"port": 8080}])

    def test_transform_string(self):
        result = self.transform("([server: 'localhost'])")

        self.assertEqual(result, [{"server": "localhost"}])

    def test_transform_nested_dictionary(self):
        result = self.transform(
            "([server: ([host: 'localhost'])])"
        )

        self.assertEqual(
            result,
            [{"server": {"host": "localhost"}}],
        )

    def test_transform_constant_declaration(self):
        result = self.transform("var port := 8080")

        self.assertEqual(
            result,
            [("constant", "port", 8080)],
        )

    def test_transform_constant_reference(self):
        result = self.transform("([port: !{port}])")

        self.assertEqual(
            result,
            [{"port": ("reference", "port")}],
        )


if __name__ == "__main__":
    unittest.main()
