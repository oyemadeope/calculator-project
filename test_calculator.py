import math

import pytest

from calculator import Calculator, exponentiate, logarithm, square_root


def make_calculator() -> Calculator:
    calculator = Calculator()
    calculator.add_operation("**", exponentiate)
    calculator.add_operation("sqrt", square_root)
    calculator.add_operation("log", logarithm)
    return calculator


def test_basic_operations() -> None:
    calculator = make_calculator()
    assert calculator.calculate(8, "+", 2) == 10
    assert calculator.calculate(8, "-", 2) == 6
    assert calculator.calculate(8, "*", 2) == 16
    assert calculator.calculate(8, "/", 2) == 4


def test_advanced_operations() -> None:
    calculator = make_calculator()
    assert calculator.calculate(2, "**", 3) == 8
    assert calculator.calculate(9, "sqrt", 0) == 3
    assert math.isclose(calculator.calculate(100, "log", 10), 2)

