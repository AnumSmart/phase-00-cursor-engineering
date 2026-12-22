# P0-008 — Журнал проверок

Дата (UTC): 2026-12-22  
Issue: https://github.com/AnumSmart/phase-00-cursor-engineering/issues/8  
Ветка: `feature/008-pytest-verification`

## Prerequisites

| Проверка | Ожидание | Факт | Результат |
|---|---|---|---|
| P0-007 в `dev` | CLI есть | Merge PR #40 → `4014dc4` | OK |
| Allowed Paths | evidence P0-008, tests/, pyproject.toml, README.md | Изменения: tests/, README.md, evidence. `pyproject.toml` уже содержал pytest — не меняли | OK |

## Pytest (валидная реализация)

| Команда | Ожидание | Факт | Exit |
|---|---|---|---|
| `python -m pytest -q` | все тесты PASS | `20 passed` | 0 |

## Контролируемый дефект

Локально в `operations.add` временно вернули `left + right + 1` (в Git не коммитили; `src/` вне Allowed Paths).

| Шаг | Команда | Факт | Exit |
|---|---|---|---|
| Дефект внесён | `python -m pytest -q` | `6 failed, 14 passed` (add 2+3 → 6 вместо 5) | 1 |
| Дефект откатан | `git diff -- src/phase0_calculator/operations.py` пустой; `python -m pytest -q` | `20 passed` | 0 |

## Доп. локальные проверки

| Команда | Факт | Exit |
|---|---|---|
| `python -m ruff check tests` | All checks passed | 0 |
| `python -m ruff format --check tests` | 2 files already formatted | 0 |
| `python -m mypy tests` | Success: no issues found in 2 source files | 0 |

CI ещё нет (P0-021) — не объявляется PASS.
