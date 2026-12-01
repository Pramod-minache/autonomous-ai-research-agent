
import ast
import operator
import re


# Only allow basic mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def safe_calculate(expression):

    if len(expression) > 100:
        raise ValueError("Expression is too long.")

    tree = ast.parse(expression, mode="eval")

    def evaluate(node):

        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Only numbers are allowed.")

            return node.value

        if isinstance(node, ast.BinOp):

            operation = OPERATORS.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operation.")

            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Pow):
                if abs(right) > 10:
                    raise ValueError("Exponent is too large.")

            result = operation(left, right)

            if not isinstance(result, (int, float)):
                raise ValueError("Invalid result.")

            if abs(result) > 1e100:
                raise ValueError("Result is too large.")

            return result

        if isinstance(node, ast.UnaryOp):

            operation = OPERATORS.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operation.")

            return operation(evaluate(node.operand))

        raise ValueError("Invalid mathematical expression.")

    return evaluate(tree)


def calculate(expression):

    print(f"\n[TOOL: CALCULATOR] Calculating: {expression}")

    try:

        # Handle natural-language percentage increase
        match = re.search(
            r"percentage\s+increase\s+from\s+"
            r"(-?\d+(?:\.\d+)?)\s+to\s+"
            r"(-?\d+(?:\.\d+)?)",
            expression,
            re.IGNORECASE
        )

        if match:

            original = float(match.group(1))
            new_value = float(match.group(2))

            if original == 0:
                return "Error: Cannot calculate percentage increase from zero."

            result = (
                (new_value - original) / original
            ) * 100

            print(f"[CALCULATOR] Result: {result}%")

            return f"{result:g}%"

        # Handle mathematical expressions
        result = safe_calculate(expression)

        print(f"[CALCULATOR] Result: {result}")

        return result

    except Exception as error:

        print(f"[CALCULATOR ERROR] {error}")

        return f"Error: {error}"
