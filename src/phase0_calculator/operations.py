"""Typed calculator domain operations. No CLI or I/O."""

from __future__ import annotations

import math

from phase0_calculator.errors import CalculatorError


def add(left: float, right: float) -> float:
    return _require_finite(left + right)


def subtract(left: float, right: float) -> float:
    return _require_finite(left - right)


def multiply(left: float, right: float) -> float:
    return _require_finite(left * right)


def divide(left: float, right: float) -> float:
    if right == 0.0:
        raise CalculatorError("division by zero is not allowed")
    return _require_finite(left / right)


def _require_finite(value: float) -> float:
    if not math.isfinite(value):
        raise CalculatorError("non-finite result")
    return value
