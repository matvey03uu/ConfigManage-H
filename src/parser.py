from pathlib import Path

from lark import Lark


GRAMMAR_PATH = Path(__file__).with_name("grammar.lark")


def create_parser():
    """Create a parser using the project grammar."""
    grammar = GRAMMAR_PATH.read_text(encoding="utf-8")
    return Lark(grammar, parser="lalr", start="start")
