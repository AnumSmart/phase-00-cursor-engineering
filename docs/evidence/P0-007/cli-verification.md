# P0-007 — Минимальный типизированный калькулятор

- **Planning ID:** P0-007
- **GitHub Issue:** https://github.com/AnumSmart/phase-00-cursor-engineering/issues/7
- **Дата (UTC):** 2026-12-21
- **Ветка:** `feature/007-minimal-calculator` → PR в `dev`
- **Зависимость:** P0-004 (#4)
- **Класс делегирования:** YELLOW

## Зачем

Нужен небольшой реальный Python-код: типизированный domain и отдельный CLI.

## Контракт

- CLI: `phase0-calc <operation> <left> <right>`
- Операции: `add`, `subtract`, `multiply`, `divide`
- Успех: число в stdout, exit `0`
- Ошибка: `ERROR: ...` в stderr, exit `2`, без traceback
- Целый результат без `.0`; дробный компактно
- `nan` / `inf` отклоняются
- Версия пакета `1.0.0`

Domain: `operations.py`. CLI: `cli.py`. Разбор входа: `parse.py`.

## Baseline

См. `verification-log.md` (команды, expected/actual, exit codes).

## Own Attempt (заполняет ученик)

- [x] Прогнала baseline-команды сама.
- [x] Понимаю: domain отдельно от CLI; tests/ не трогали (это P0-008).
- [x] Режимы Cursor: Agent
- [x] Приняла от Agent: domain + CLI + evidence
- [x] Отклонила / изменила: не добавляла pytest и операции modulo/abs-diff
