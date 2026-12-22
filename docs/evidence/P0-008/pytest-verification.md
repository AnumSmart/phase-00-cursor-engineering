# P0-008 — Pytest verification

- **Planning ID:** P0-008
- **GitHub Issue:** https://github.com/AnumSmart/phase-00-cursor-engineering/issues/8
- **Дата (UTC):** 2026-12-22
- **Ветка:** `feature/008-pytest-verification` → PR в `dev`
- **Зависимость:** P0-007 (#7) — merge PR #40 в `dev` (`4014dc4`)
- **Класс делегирования:** YELLOW

## Зачем

Работающий CLI без автотестов не даёт объективной проверки регрессий.

## Файлы

| Путь | Назначение |
|---|---|
| `tests/test_calculator.py` | domain: 4 операции, ноль, отрицательные, дробные, деление на 0, nan/inf |
| `tests/test_cli.py` | CLI: stdout/stderr, exit 0/2 |

`src/` в этой задаче не менялся. Контролируемый дефект вносился только локально и был откатан.

## Покрытие

См. `verification-log.md`.

## Own Attempt (заполняет ученик)

- [x] Прогнала `python -m pytest -q` сама и увидела зелёный результат.
- [x] Понимаю: контролируемый дефект должен сделать тесты красными, откат — снова зелёными.
- [x] Режимы Cursor: Agent
- [x] Приняла от Agent: тесты + evidence
- [x] Отклонила / изменила: не оставляла дефект в src и не меняла код калькулятора
