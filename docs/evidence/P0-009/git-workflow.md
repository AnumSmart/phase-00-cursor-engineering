# P0-009 — Local Git and Diff Review

- **Planning ID:** P0-009
- **GitHub Issue:** https://github.com/AnumSmart/phase-00-cursor-engineering/issues/9
- **Дата (UTC):** 2026-12-27
- **Ветка:** `fix/009-error-message` → PR в `dev`
- **База:** `origin/dev` после merge P0-008 (PR #41, `b701409`)
- **Зависимость:** P0-007 (#7)
- **Класс делегирования:** YELLOW — Learner сама смотрит diff и делает commit

## Зачем

До Agent нужно уметь: branch, status, diff, stage, commit, self-review.

## Bounded изменение

Только тексты ошибок и согласованные проверки в тестах. Арифметика не менялась.

| Файл | Было | Стало |
|---|---|---|
| `operations.py` | `division by zero` | `division by zero is not allowed` |
| `cli.py` | `expected: ...` | `expected exactly 3 arguments: ...` |
| `parse.py` | `non-finite number` | `non-finite number is not allowed` |
| `tests/test_calculator.py` | старые подстроки | новые тексты ошибок |

Файлы P0-008 (`tests/test_*.py`, `docs/evidence/P0-008/`) остаются в папке: они уже в `dev`.

## Git-команды (Learner выполняет сама)

| Шаг | Команда | Expected |
|---|---|---|
| branch | `git branch --show-current` | `fix/009-error-message` |
| status до stage | `git status` | изменены только Allowed Paths, unstaged |
| diff unstaged | `git diff` | тексты ошибок, без правок формул |
| stage | `git add src/phase0_calculator tests/test_calculator.py docs/evidence/P0-009` | файлы staged |
| status после stage | `git status` | `Changes to be committed` |
| diff staged | `git diff --cached` | тот же bounded diff |
| commit | после self-review | новый SHA |

PR в `dev` обязателен.

## Own Attempt (заполняет ученик)

- [x] Сама выполнила branch / status / diff / stage; commit попросила сделать после self-review.
- [x] В diff нет чужих файлов и нет изменения арифметики.
- [x] Режимы Cursor: Agent
- [x] Приняла от Agent: bounded правка текстов ошибок + evidence
- [x] Отклонила / изменила: не меняла формулы калькулятора
