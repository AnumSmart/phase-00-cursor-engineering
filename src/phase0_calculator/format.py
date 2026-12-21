"""Format calculator results for stdout."""

from __future__ import annotations

import math

from phase0_calculator.errors import CalculatorError


def format_result(value: float) -> str:
    if not math.isfinite(value):
        raise CalculatorError("non-finite result")
    if value == 0.0:
        return "0"
    if value.is_integer():
        return str(int(value))
    return format(value, ".15g")
