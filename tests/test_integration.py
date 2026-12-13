import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


class TestIntegration(unittest.TestCase):

    def run_program(self, source):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "config.cfg"
            input_path.write_text(source, encoding="utf-8")

            return subprocess.run(
                [
                    sys.executable,
                    str(PROJECT_ROOT / "src" / "main.py"),
                    "--input",
                    str(input_path),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                cwd=PROJECT_ROOT,
                check=False,
            )

    def test_simple_configuration(self):
        source = "([server: 'localhost', port: 8080])"

        result = self.run_program(source)

        self.assertEqual(result.returncode, 0)
        self.assertIn('server = "localhost"', result.stdout)
        self.assertIn("port = 8080", result.stdout)

    def test_nested_configuration(self):
        source = (
            "([server: ([host: 'localhost', port: 8080])])"
        )

        result = self.run_program(source)

        self.assertEqual(result.returncode, 0)
        self.assertIn("[server]", result.stdout)
        self.assertIn('host = "localhost"', result.stdout)

    def test_configuration_with_constant(self):
        source = (
            "var port := 8080\n"
            "([server: 'localhost', port: !{port}])"
        )

        result = self.run_program(source)

        self.assertEqual(result.returncode, 0)
        self.assertIn("port = 8080", result.stdout)

    def test_invalid_configuration(self):
        source = "([server 'localhost'])"

        result = self.run_program(source)

        self.assertEqual(result.returncode, 1)
        self.assertIn("Syntax error:", result.stdout)

    def test_unknown_constant(self):
        source = "([port: !{unknown}])"

        result = self.run_program(source)

        self.assertEqual(result.returncode, 1)
        self.assertIn("Unknown constant", result.stdout)


if __name__ == "__main__":
    unittest.main()