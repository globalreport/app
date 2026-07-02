def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def calculate(a, op, b):
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }
    if op not in operations:
        raise ValueError(f"Unsupported operator: {op}")
    return operations[op](a, b)


def main():
    print("Simple Calculator (type 'q' to quit)")
    while True:
        expr = input("Enter expression (e.g. 3 + 4): ").strip()
        if expr.lower() == "q":
            break

        parts = expr.split()
        if len(parts) != 3:
            print("Invalid format. Use: <number> <operator> <number>")
            continue

        num1_str, op, num2_str = parts
        try:
            num1 = float(num1_str)
            num2 = float(num2_str)
            result = calculate(num1, op, num2)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
