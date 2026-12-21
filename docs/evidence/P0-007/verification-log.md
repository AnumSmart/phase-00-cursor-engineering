# P0-007 — Журнал проверок

Дата (UTC): 2026-12-21  
Issue: https://github.com/AnumSmart/phase-00-cursor-engineering/issues/7  
Ветка: `feature/007-minimal-calculator`

## Prerequisites

| Проверка | Ожидание | Факт | Результат |
|---|---|---|---|
| P0-004 в `dev` | skeleton и pyproject есть | `origin/dev` содержит skeleton | OK |
| Allowed Paths | evidence P0-007, pyproject, src/phase0_calculator, README, examples | Изменения только там | OK |
| `tests/` | Не в Allowed Paths P0-007 | Не меняли | OK |

## Установка

| Команда | Ожидание | Факт | Exit |
|---|---|---|---|
| `python -m pip install -e ".[dev]"` | пакет ставится, появляется `phase0-calc` | Successfully installed `phase0-calculator-1.0.0` | 0 |

## CLI baseline

Прогон: `.venv\Scripts\phase0-calc.exe` после editable install. stderr/stdout разделены.

| Команда | Expected stdout | Expected exit | Actual stdout | Actual stderr | Actual exit |
|---|---|---|---|---|---|
| `phase0-calc add 2 3` | `5` | 0 | `5` | пусто | 0 |
| `phase0-calc subtract 10 4` | `6` | 0 | `6` | пусто | 0 |
| `phase0-calc multiply 6 7` | `42` | 0 | `42` | пусто | 0 |
| `phase0-calc divide 10 4` | `2.5` | 0 | `2.5` | пусто | 0 |
| `phase0-calc divide 1 2` | `0.5` | 0 | `0.5` | пусто | 0 |
| `phase0-calc divide 10 0` | пусто | 2 + `ERROR:` | пусто | `ERROR: division by zero` | 2 |
| `phase0-calc modulo 10 3` | пусто | 2 + `ERROR:` | пусто | `ERROR: unknown operation: modulo` | 2 |
| `phase0-calc add nan 1` | пусто | 2 + `ERROR:` | пусто | `ERROR: non-finite number` | 2 |
| `phase0-calc add inf 1` | пусто | 2 + `ERROR:` | пусто | `ERROR: non-finite number` | 2 |

## Доп. локальные проверки (не заменяют P0-008)

| Команда | Факт | Exit |
|---|---|---|
| `python -m ruff check src` | All checks passed | 0 |
| `python -m ruff format --check src` | 6 files already formatted | 0 |
| `python -m mypy src` | Success: no issues found in 6 source files | 0 |

pytest не запускали: каталог `tests/` вне scope P0-007 (P0-008).
