def calculate(a, b, operation):
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    raise ValueError("Unsupported operation")


if __name__ == "__main__":
    try:
        a = float(input("First number: "))
        op = input("Operation (+, -, *, /): ").strip()
        b = float(input("Second number: "))
        print("Result:", calculate(a, b, op))
    except ValueError as error:
        print("Error:", error)
