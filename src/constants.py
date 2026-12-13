CONSTANT_STATEMENT_LENGTH = 3
REFERENCE_TUPLE_LENGTH = 2


class ConstantProcessor:
    """Process constant declarations and references."""

    def __init__(self):
        self.constants = {}

    def process(self, statements):
        """Process statements and return configuration dictionaries."""
        result = []

        for statement in statements:
            if (
                isinstance(statement, tuple)
                and len(statement) == CONSTANT_STATEMENT_LENGTH
                and statement[0] == "constant"
            ):
                self._declare(statement)
            else:
                result.append(self._resolve(statement))

        return result

    def _declare(self, statement):
        """Register a constant declaration."""
        _, name, value = statement

        if name in self.constants:
            raise ValueError(f"Constant '{name}' is already declared")

        self.constants[name] = self._resolve(value)

    def _resolve(self, value):
        """Resolve constant references recursively."""
        if (
            isinstance(value, tuple)
            and len(value) == REFERENCE_TUPLE_LENGTH
        ):
            if value[0] == "reference":
                name = value[1]

                if name not in self.constants:
                    raise ValueError(f"Unknown constant '{name}'")

                return self.constants[name]

        if isinstance(value, dict):
            return {
                key: self._resolve(item)
                for key, item in value.items()
            }

        return value
