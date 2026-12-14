import ast
import operator
import sys

_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

# Bound on expression size and parse depth, so hostile or accidental
# inputs cannot exhaust memory or the stack.
_MAX_EXPRESSION_LENGTH = 1000


def _evaluate(node):
    """Recursively evaluate a parsed arithmetic node."""
    if isinstance(node, ast.Expression):
        return _evaluate(node.body)

    if isinstance(node, ast.Constant):
        # Exact type check: rejects bools (a subclass of int) and any
        # non-numeric constant.
        value = node.value
        if type(value) not in (int, float):
            raise ValueError("Only numbers are allowed")
        return value

    if isinstance(node, ast.BinOp) and type(node.op) in _BIN_OPS:
        left = _evaluate(node.left)
        right = _evaluate(node.right)
        return _BIN_OPS[type(node.op)](left, right)

    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
        return _UNARY_OPS[type(node.op)](_evaluate(node.operand))

    raise ValueError("Unsupported expression")


def calculate(expression):
    """Evaluate a mathematical expression safely.

    Supports +, -, *, /, parentheses, decimals and unary +/-.
    Anything else (names, calls, exponentiation, etc.) is rejected.
    """
    expression = expression.strip()

    if not expression:
        raise ValueError("Empty expression")

    if len(expression) > _MAX_EXPRESSION_LENGTH:
        raise ValueError("Expression too long")

    try:
        tree = ast.parse(expression, mode="eval")
    except (SyntaxError, MemoryError, RecursionError):
        raise ValueError("Invalid expression")

    try:
        return _evaluate(tree)
    except ZeroDivisionError:
        raise ValueError("Division by zero")
    except OverflowError:
        raise ValueError("Result too large")
    except RecursionError:
        raise ValueError("Expression too deeply nested")


def interactive_mode():
    """Run calculator in interactive mode."""
    print("Minimalist CLI Calculator")
    print("Enter expressions or 'q' to quit\n")

    while True:
        try:
            expression = input("> ")

            if expression.lower() in ["q", "quit", "exit"]:
                break

            if not expression.strip():
                continue

            result = calculate(expression)
            print(f"= {result}\n")

        except ValueError as e:
            print(f"Error: {e}\n")
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except EOFError:
            break


def main():
    if len(sys.argv) > 1:
        # Command-line mode: evaluate expression from arguments
        expression = " ".join(sys.argv[1:])
        try:
            result = calculate(expression)
            print(result)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        # Interactive mode
        interactive_mode()


if __name__ == "__main__":
    main()
