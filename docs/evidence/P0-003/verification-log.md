# P0-003 — Журнал проверок

Дата (UTC): 2026-12-10  
Issue: https://github.com/AnumSmart/phase-00-cursor-engineering/issues/3  
Ветка: `docs/003-config-boundaries`

## Prerequisites

| Проверка | Ожидание | Факт | Результат |
|---|---|---|---|
| База от `dev` | Ветка от актуального `origin/dev` | От `ca87149` (merge P0-002 PR #34) | OK |
| Allowed Paths | Только `docs/evidence/P0-003/` и `docs/cursor/` | Файлы создаём только там | OK |
| Настоящие credentials | Не публиковать | В матрице только redact-примеры | OK |

## Task-specific

| # | Действие | Ожидание | Факт | Результат |
|---|---|---|---|---|
| 1 | Создать allow/deny matrix | Категории project-controlled, user-local, forbidden + примеры | Файл `allow-deny-matrix.md` | OK |
| 2 | Исключить из Git чувствительное | User Rules, tokens, machine paths, permissions, chat history, secret-bearing MCP описаны как вне Git | Разделы B и C матрицы | OK (описание); подтверждение Mentor — отдельно |
| 3 | Безопасные примеры | Нет реальных секретов | Используются `<PASSWORD_REDACTED>`, `sk-***REDACTED***` | OK |

## Repo spot-check (без раскрытия секретов)

| Команда / действие | Ожидание | Факт |
|---|---|---|
| Список tracked paths в рабочей ветке относительно `origin/dev` | Только docs в scope задачи | После коммита: только файлы P0-003 + docs/cursor notes |
| Поиск явных маркеров в новых markdown | Нет реальных токенов/паролей | В текстах только redact-плейсхолдеры и категории |

`UNKNOWN` как PASS не объявлялся. Финальное «Mentor подтвердил security boundary» — колонка/решение Mentor, не Cursor.

## Границы

- Не создавали `.cursor/rules/`, `prompts/`, `AGENTS.md` «заранее» вне их Issues — только описали, что они *будут* project-controlled.
- Код калькулятора не трогали.
