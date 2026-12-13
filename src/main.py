import argparse
from pathlib import Path

from constants import ConstantProcessor
from parser import create_parser
from toml_generator import generate_toml
from transformer import ConfigTransformer


def parse_arguments():
    """Parse command-line arguments."""
    argument_parser = argparse.ArgumentParser(
        description="Configuration language to TOML translator"
    )
    argument_parser.add_argument(
        "--input",
        required=True,
        help="Path to the input configuration file",
    )
    return argument_parser.parse_args()


def main():
    """Run the configuration language translator."""
    arguments = parse_arguments()
    input_path = Path(arguments.input)

    try:
        source = input_path.read_text(encoding="utf-8")
        syntax_tree = create_parser().parse(source)
        parsed_data = ConfigTransformer().transform(syntax_tree)
        resolved_data = ConstantProcessor().process(parsed_data)
        toml_text = generate_toml(resolved_data)
        print(toml_text, end="")

    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        return 1

    except Exception as error:
        from lark.exceptions import LarkError

        if isinstance(error, LarkError):
            print(f"Syntax error: {error}")
            return 1
        raise

    return 0


if __name__ == "__main__":
    raise SystemExit(main())