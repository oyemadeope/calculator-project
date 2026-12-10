"""Object-oriented calculator with extensible operations."""

import math
from typing import Callable


Number = int | float
Operation = Callable[[Number, Number], Number]


def exponentiate(first: Number, second: Number) -> Number:
    return first ** second


def square_root(first: Number, second: Number = 0) -> Number:
    del second  # The calculator interface accepts two operands for every operation.
    if first < 0:
        raise ValueError("square root is undefined for negative numbers")
    return math.sqrt(first)


def logarithm(first: Number, second: Number = 10) -> Number:
    """Return log(first, second), using base 10 when no base is supplied."""
    if first <= 0 or second <= 0 or second == 1:
        raise ValueError("logarithm requires a positive number and a valid base")
    return math.log(first, second)


class Calculator:
    """Calculator whose operations can be extended at runtime."""

    def __init__(self) -> None:
        self.operations: dict[str, Operation] = {}
        self.init()

    def init(self) -> None:
        """Initialize the calculator's built-in operations."""
        self.operations.update(
            {
                "+": lambda first, second: first + second,
                "-": lambda first, second: first - second,
                "*": lambda first, second: first * second,
                "/": self._divide,
            }
        )

    @staticmethod
    def _divide(first: Number, second: Number) -> Number:
        if second == 0:
            raise ZeroDivisionError("cannot divide by zero")
        return first / second

    def add_operation(self, symbol: str, function: Operation) -> None:
        if not isinstance(symbol, str) or not symbol.strip():
            raise ValueError("operation symbol must be a non-empty string")
        if not callable(function):
            raise TypeError("operation must be callable")
        self.operations[symbol] = function

    def calculate(self, first: Number, symbol: str, second: Number) -> Number:
        try:
            if not isinstance(first, (int, float)) or isinstance(first, bool):
                raise TypeError("the first value must be a number")
            if not isinstance(second, (int, float)) or isinstance(second, bool):
                raise TypeError("the second value must be a number")
            if symbol not in self.operations:
                raise ValueError(f"unknown operation: {symbol}")
            return self.operations[symbol](first, second)
        except (ArithmeticError, TypeError, ValueError) as error:
            print(f"Error: {error}")
            raise


def read_number(prompt: str) -> float:
    value = input(prompt).strip()
    try:
        number = float(value)
    except ValueError as error:
        raise TypeError("input must be a number") from error
    if not isinstance(number, (int, float)):
        raise TypeError("input must be a number")
    return number


def main() -> None:
    calculator = Calculator()
    calculator.add_operation("**", exponentiate)
    calculator.add_operation("sqrt", square_root)
    calculator.add_operation("log", logarithm)

    print("Calculator: +, -, *, /, **, sqrt, log")
    print("For sqrt, enter any second number; it is ignored.")
    print("For log, the second number is the base (default base 10 is not used interactively).")

    while True:
        try:
            first = read_number("First number: ")
            symbol = input("Operation: ").strip()
            second = read_number("Second number: ")
            result = calculator.calculate(first, symbol, second)
            print(f"Result: {result}")
        except (TypeError, ValueError) as error:
            print(f"Error: {error}")

        if input("Perform another calculation? (y/n): ").strip().lower() != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
