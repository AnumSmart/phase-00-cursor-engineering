# P0-006 — Журнал проверок

Дата первого лога (UTC): 2026-12-18  
Дата обновления после review (UTC): 2026-12-21  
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
| 2 | PR template (первая версия) | Контракт на момент реализации | 12 секций; review: не соответствует §9 от 2026-12-08 | CHANGES_REQUIRED на `ef1aaa2` |
| 3 | PR template после правки | 4 раздела §9 | `What was done`, `Implementation notes`, `How to test`, `Related` | OK |
| 4 | Не calculator-only | Универсальный текст | Calculator только в комментариях-примерах | OK |
| 5 | Список файлов в Git | Только Allowed Paths | См. `git diff --name-only` | OK |

## Review PR #39

- Коммит `ef1aaa2`: CHANGES_REQUIRED — PR-шаблон с 12 секциями.
- После правки: новый коммит, повторное ревью. Вердикт `ef1aaa2` на новый SHA не переносится автоматически.

## Границы

- `.github/README.md` и прочий skeleton не расширяли вне Allowed Paths.  
- Issue #6 AC про «12 полей PR» не меняли (вне Allowed Paths / решение Mentor).  
- Секреты не добавлялись.
