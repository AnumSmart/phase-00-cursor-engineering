"""Parse CLI operands as finite floats."""

from __future__ import annotations

import math

from phase0_calculator.errors import CalculatorError


def parse_operand(raw: str) -> float:
    try:
        value = float(raw)
    except ValueError as exc:
        raise CalculatorError(f"invalid number: {raw}") from exc
    if not math.isfinite(value):
        raise CalculatorError("non-finite number is not allowed")
    return value
