"""CLI tests: stdout, stderr, and exit codes."""

from __future__ import annotations

import pytest

from phase0_calculator.cli import main


def test_cli_success_stdout_and_exit_zero(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["add", "2", "3"]) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "5"
    assert captured.err == ""


def test_cli_four_operations(capsys: pytest.CaptureFixture[str]) -> None:
    cases = (
        (["subtract", "10", "4"], "6"),
        (["multiply", "6", "7"], "42"),
        (["divide", "10", "4"], "2.5"),
        (["divide", "1", "2"], "0.5"),
    )
    for argv, expected in cases:
        assert main(argv) == 0
        captured = capsys.readouterr()
        assert captured.out.strip() == expected
        assert captured.err == ""


def test_cli_integer_result_without_dot_zero(
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert main(["add", "1", "2"]) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "3"
    assert ".0" not in captured.out


@pytest.mark.parametrize(
    "argv",
    [
        ["divide", "10", "0"],
        ["modulo", "10", "3"],
        ["add", "nan", "1"],
        ["add", "inf", "1"],
        ["add", "-inf", "1"],
        ["add", "abc", "1"],
        ["add", "2"],
        ["add", "2", "3", "4"],
    ],
)
def test_cli_errors_stderr_and_exit_two(
    argv: list[str],
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert main(argv) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err.startswith("ERROR:")
