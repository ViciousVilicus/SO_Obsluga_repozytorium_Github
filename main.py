#!/usr/bin/env python3

def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(a: float, operator: str, b: float) -> float:
    if operator not in OPERATIONS:
        raise ValueError(f"Unknown operator: {operator}")
    return OPERATIONS[operator](a, b)


def main() -> None:
    print("Simple Calculator")
    print("Operations: +, -, *, /")
    print("Type 'q' to quit\n")

    while True:
        first = input("First number: ")
        if first.lower() == "q":
            break

        operator = input("Operator (+, -, *, /): ")
        if operator.lower() == "q":
            break

        second = input("Second number: ")
        if second.lower() == "q":
            break

        try:
            result = calculate(float(first), operator, float(second))
            print(f"Result: {result}\n")
        except ValueError as error:
            print(f"Error: {error}\n")


if __name__ == "__main__":
    main()
