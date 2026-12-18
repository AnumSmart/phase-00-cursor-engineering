# P0-006 — Журнал проверок

Дата (UTC): 2026-12-18  
Issue: https://github.com/AnumSmart/phase-00-cursor-engineering/issues/6  
Ветка: `docs/006-issue-pr-templates`

## Prerequisites

| Проверка | Ожидание | Факт | Результат |
|---|---|---|---|
| P0-004 в `dev` | Dependency закрыта | Merge PR #37 на `origin/dev` | OK |
| Allowed Paths | `docs/evidence/P0-006/`; `.github/ISSUE_TEMPLATE/`; `.github/PULL_REQUEST_TEMPLATE.md` | Изменения только там | OK |

## Task-specific

| # | Действие | Ожидание | Факт | Результат |
|---|---|---|---|---|
| 1 | Issue template | Все 12 полей | `phase0-task.md` — таблица в `templates-verification.md` | OK |
| 2 | PR template | Все 12 полей | `PULL_REQUEST_TEMPLATE.md` | OK |
| 3 | Не calculator-only | Универсальный текст | Calculator только в комментариях-примерах | OK |
| 4 | Список файлов в Git | Только Allowed Paths | См. `git diff --name-only` при коммите | OK |

## Границы

- `.github/README.md` и прочий skeleton не расширяли вне Allowed Paths.  
- Секреты не добавлялись.
