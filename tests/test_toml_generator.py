import unittest

from src.toml_generator import generate_toml


class TestTomlGenerator(unittest.TestCase):

    def test_generate_simple_toml(self):
        data = [{"server": "localhost", "port": 8080}]

        result = generate_toml(data)

        self.assertIn('server = "localhost"', result)
        self.assertIn("port = 8080", result)

    def test_generate_nested_toml(self):
        data = [
            {
                "server": {
                    "host": "localhost",
                    "port": 8080,
                }
            }
        ]

        result = generate_toml(data)

        self.assertIn("[server]", result)
        self.assertIn('host = "localhost"', result)
        self.assertIn("port = 8080", result)

    def test_generate_toml_without_root_dictionary(self):
        with self.assertRaises(ValueError):
            generate_toml([8080])


if __name__ == "__main__":
    unittest.main()
