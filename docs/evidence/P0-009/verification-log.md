# P0-009 — Журнал проверок

Дата первого лога (UTC): 2026-12-27  
Дата обновления после review PR #42 (UTC): 2026-12-28  
Issue: https://github.com/AnumSmart/phase-00-cursor-engineering/issues/9  
Ветка: `fix/009-error-message`

## Prerequisites

| Проверка | Ожидание | Факт | Результат |
|---|---|---|---|
| P0-007 в `dev` | CLI есть | Merge PR #40 | OK |
| P0-008 в `dev` | тесты на месте | Merge PR #41 | OK |
| Allowed Paths | src/; tests/; docs/evidence/P0-009/ | правки только там | OK |
| База PR | `dev` | после Edit base = `dev` (REV закрыт) | OK |

## AC-01 — фактические выводы git (Learner, 2026-12-27)

| Команда | Actual |
|---|---|
| `git branch --show-current` | `fix/009-error-message` |
| `git status` (до add) | modified: `src/phase0_calculator/cli.py`, `operations.py`, `parse.py`, `tests/test_calculator.py`; untracked: `docs/evidence/P0-009/` |
| `git diff` | только тексты ошибок; арифметика не менялась |
| `git add …` | stage выполнен Learner |
| `git status` (после add) | `Changes to be committed`: 6 files |
| `git diff --cached` | тот же bounded набор |
| commit | `9e862e6` Ирина `fix: clarify calculator error messages without changing arithmetic` |
| review-fix commit | `4ae59b9` Ирина `fix: restore spec error texts and record P0-009 git evidence` |

Фраза «commit ещё не сделан» больше не действует: commit `9e862e6` есть.

## Review fix 2026-12-28

| Действие | Факт |
|---|---|
| Вернуть §4 тексты | `division by zero`, `non-finite number`, `expected: <operation> <left> <right>` |
| Оставить bounded улучшение | `unknown operation: …; allowed: add, subtract, multiply, divide` |
| `python -m pytest -q` | `20 passed`, exit 0 |
| `phase0-calc add 2 3` | stdout `5`, exit 0 |
| `phase0-calc divide 10 0` | `ERROR: division by zero`, exit 2 |
| `phase0-calc add nan 1` | `ERROR: non-finite number`, exit 2 |
| `phase0-calc add 2` | `ERROR: expected: <operation> <left> <right>`, exit 2 |
| `phase0-calc modulo 10 3` | `ERROR: unknown operation: modulo; allowed: add, subtract, multiply, divide`, exit 2 |

## Self-review

- Формулы `left + right`, `/`, `*` не менялись.
- CLI по-прежнему печатает `ERROR:` в stderr.
- Секретов нет.
