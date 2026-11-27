"""A small command-line calculator."""
import sys


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    """Return a divided by b, rounded to 4 decimal places."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return round(a / b, 4)


OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide}


def calculate(a, op, b):
    if op not in OPERATIONS:
        raise ValueError(f"Unknown operator: {op}")
    return OPERATIONS[op](a, b)


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 3:
        print("Usage: python calculator.py <number> <+ - * /> <number>")
        return 1
    try:
        result = calculate(float(args[0]), args[1], float(args[2]))
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
