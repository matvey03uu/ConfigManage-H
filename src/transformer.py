from lark import Transformer


class ConfigTransformer(Transformer):
    """Convert the parsed configuration tree into Python objects."""

    def __default_token__(self, token):
        """Convert number and string tokens into Python values."""
        if token.type == "NUMBER":
            return int(token)

        if token.type == "STRING":
            return str(token)[1:-1]

        return token

    def start(self, children):
        return list(children)

    def pair(self, children):
        return str(children[0]), children[1]

    def dictionary(self, children):
        return dict(children)

    def constant_reference(self, children):
        return ("reference", str(children[0]))

    def constant_declaration(self, children):
        name = str(children[0])
        value = children[1]
        return ("constant", name, value)
