"""CLI entry point: phase0-calc <operation> <left> <right>."""

from __future__ import annotations

import sys
from collections.abc import Callable, Sequence

from phase0_calculator.errors import CalculatorError
from phase0_calculator.format import format_result
from phase0_calculator.operations import add, divide, multiply, subtract
from phase0_calculator.parse import parse_operand

Operation = Callable[[float, float], float]

OPERATIONS: dict[str, Operation] = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    try:
        result = _run(args)
    except CalculatorError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(result)
    return 0


def _run(args: list[str]) -> str:
    if len(args) != 3:
        raise CalculatorError("expected: <operation> <left> <right>")
    name, left_raw, right_raw = args
    operation = OPERATIONS.get(name)
    if operation is None:
        raise CalculatorError(
            f"unknown operation: {name}; allowed: add, subtract, multiply, divide"
        )
    left = parse_operand(left_raw)
    right = parse_operand(right_raw)
    return format_result(operation(left, right))


if __name__ == "__main__":
    raise SystemExit(main())
