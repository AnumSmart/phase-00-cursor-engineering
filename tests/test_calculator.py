"""Domain tests for the four calculator operations."""

from __future__ import annotations

import pytest

from phase0_calculator.errors import CalculatorError
from phase0_calculator.format import format_result
from phase0_calculator.operations import add, divide, multiply, subtract
from phase0_calculator.parse import parse_operand


def test_add_subtract_multiply_divide() -> None:
    assert add(2.0, 3.0) == 5.0
    assert subtract(10.0, 4.0) == 6.0
    assert multiply(6.0, 7.0) == 42.0
    assert divide(10.0, 4.0) == 2.5


def test_zero_operands() -> None:
    assert add(0.0, 0.0) == 0.0
    assert subtract(5.0, 5.0) == 0.0
    assert multiply(0.0, 7.0) == 0.0
    assert divide(0.0, 4.0) == 0.0


def test_negative_operands() -> None:
    assert add(-2.0, 3.0) == 1.0
    assert subtract(-10.0, 4.0) == -14.0
    assert multiply(-2.0, 3.0) == -6.0
    assert divide(-9.0, 3.0) == -3.0


def test_fractional_operands() -> None:
    assert divide(1.0, 2.0) == 0.5
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_division_by_zero() -> None:
    with pytest.raises(CalculatorError, match="division by zero is not allowed"):
        divide(10.0, 0.0)


def test_parse_rejects_nan_and_inf() -> None:
    with pytest.raises(CalculatorError, match="non-finite number is not allowed"):
        parse_operand("nan")
    with pytest.raises(CalculatorError, match="non-finite number is not allowed"):
        parse_operand("inf")
    with pytest.raises(CalculatorError, match="non-finite number is not allowed"):
        parse_operand("-inf")


def test_parse_rejects_invalid_number() -> None:
    with pytest.raises(CalculatorError, match="invalid number"):
        parse_operand("abc")


def test_format_integer_without_dot_zero() -> None:
    assert format_result(5.0) == "5"
    assert format_result(0.0) == "0"
    assert format_result(-6.0) == "-6"


def test_format_fraction_compact() -> None:
    assert format_result(2.5) == "2.5"
    assert format_result(0.5) == "0.5"
