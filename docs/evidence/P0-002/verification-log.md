# P0-002 — Журнал проверок

Дата (UTC): 2026-12-09  
Issue: https://github.com/AnumSmart/phase-00-cursor-engineering/issues/2  
Ветка: `docs/002-capability-routing`

## Prerequisites

| Проверка | Ожидание | Факт | Результат |
|---|---|---|---|
| P0-001 merged в `dev` | Evidence baseline доступен | PR #33 в `origin/dev` (`05b68ca`); есть `docs/evidence/P0-001/` | OK |
| Allowed Paths | Только `docs/evidence/P0-002/` и `docs/cursor/` | Файлы создаём только там | OK |
| Секреты / личные пути | Не попадали в Git | Не записывали | OK |

## Основание для маршрутов

Источник availability — `docs/evidence/P0-001/environment-matrix.md`.

| Capability | Действие в P0-002 | Итог маршрута (предложение) |
|---|---|---|
| Agent | Перечитали evidence P0-001: Agent использовался | `VERIFY` |
| Context Selection | Перечитали evidence P0-001 | `VERIFY` |
| Terminal Permissions | Перечитали evidence P0-001 | `VERIFY` |
| Ask / Plan / Debug | Новых упражнений не запускали | `VERIFY-PENDING` |
| Rules / Skills / Prompt Engineering | Артефактов репозитория всё ещё нет / Skill не внедряли | `VERIFY-PENDING` |
| Diff Review | Diff UI не открывали | `VERIFY-PENDING` |
| Git Integration | CLI уже наблюдался; UI Cursor не проверяли заново | `VERIFY-PENDING` |

Новых shell-проверок окружения в P0-002 не требовалось: задача про **routing**, не про повторный baseline.

## Границы

- `.cursor/skills/` не создавали.
- Код калькулятора, `pyproject.toml`, CI не трогали.
- Итоговое утверждение routing — за Mentor (RED).
