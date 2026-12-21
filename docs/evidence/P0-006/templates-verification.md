# P0-006 — Issue и PR templates

- **Planning ID:** P0-006
- **GitHub Issue:** https://github.com/AnumSmart/phase-00-cursor-engineering/issues/6
- **Дата первого evidence (UTC):** 2026-12-18
- **Дата правки по review (UTC):** 2026-12-21
- **Ветка:** `docs/006-issue-pr-templates` → PR в `dev`
- **Зависимость:** P0-004 (#4) — в `dev` (PR #37)
- **Класс делегирования:** YELLOW — нужен Own Attempt

## Зачем

Без единых шаблонов теряются поля требований, проверок и Cursor disclosure.

## Файлы

| Путь | Назначение |
|---|---|
| `.github/ISSUE_TEMPLATE/phase0-task.md` | Issue template с 12 полями |
| `.github/ISSUE_TEMPLATE/config.yml` | отключить blank issues |
| `.github/PULL_REQUEST_TEMPLATE.md` | PR template — 4 раздела §9 (с 2026-12-08) |

## Issue — 12 полей Master Plan

| # | Поле | В шаблоне |
|---|---|---|
| 1 | Goal | да |
| 2 | Current State | да |
| 3 | Learning Objective | да |
| 4 | Scope | да |
| 5 | Allowed Paths | да |
| 6 | Non-Goals | да |
| 7 | Acceptance Criteria | да |
| 8 | Verification | да |
| 9 | Expected Evidence | да |
| 10 | Delegation Class | да |
| 11 | Dependencies | да |
| 12 | Stop Conditions | да |

## PR — действующий контракт §9 (4 раздела)

С 2026-12-08 PR-контракт в спецификации — четыре раздела. Первая версия шаблона содержала устаревшие 12 полей; review PR #39 потребовал выровнять шаблон с §9.

| # | Раздел | В шаблоне |
|---|---|---|
| 1 | What was done | да |
| 2 | Implementation notes | да (включая Cursor usage) |
| 3 | How to test | да |
| 4 | Related (`Closes #`, `Parent: #`) | да |

AC Issue #6 («12 полей PR Contract») описывает прежнюю редакцию §9. Согласование AC со спецификацией — решение Mentor; в репозитории шаблон следует действующему §9.

## Calculator-only?

Нет. Шаблоны универсальные. Упоминание calculator — только как безопасный HTML-комментарий / пример пути, не как единственный тип задач.

## Own Attempt (заполняет ученик)

- [x] Открыла шаблоны и сверила 12 полей Issue со списком.
- [x] Понимаю: шаблоны общие, не «только калькулятор».
- [x] Режимы Cursor: Agent
- [x] Приняла от Agent: Issue/PR templates + evidence
- [x] Отклонила / изменила: не делала calculator-only шаблоны; по review заменила 12 секций PR-шаблона на 4 раздела §9
