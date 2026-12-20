# P0-005 — Журнал проверок

Дата первого лога (UTC): 2026-12-14  
Дата обновления после осмотра Board (UTC): 2026-12-18  
Issue: https://github.com/AnumSmart/phase-00-cursor-engineering/issues/5  
Ветка: `docs/005-developer-board`

## Prerequisites

| Проверка | Ожидание | Факт | Результат |
|---|---|---|---|
| P0-004 в `dev` | Dependency закрыта | Merge PR #37 → `8ff1eb7` на `origin/dev` | OK |
| Allowed Paths | Только `docs/evidence/P0-005/` (+ настройки GitHub Project вне Git) | Evidence только здесь | OK |
| `gh` CLI | Опционально для API-проверок | Не установлен на машине Learner | `UNKNOWN` для API; UI-осмотр Learner — отдельно |

## Task-specific

| # | Действие | Ожидание | Факт | Результат |
|---|---|---|---|---|
| 1 | Зафиксировать контракт Board | 8 статусов + 4 поля + M0–M7 + Approved≠Done | `board-contract.md` | OK |
| 2 | Наблюдаемая проверка статусов/полей | Все пункты OBSERVED | 2026-12-14: 404; 2026-12-18: Learner осмотрела Board, все пункты подтверждены | `OBSERVED` |
| 3 | M0–M7 назначаемы | Видны в UI | Learner подтвердила 2026-12-18 | `OBSERVED` |
| 4 | Approved→Done | Нет авто-Done без авторизации | Learner подтвердила Approved ≠ Done | `OBSERVED` |

## Хронология доступа

1. 2026-12-14 — `https://github.com/users/AnumSmart/projects/3` → 404 → Blocked + эскалация Mentor.  
2. 2026-12-18 — Learner: Board доступен, все статусы/поля/M0–M7 просмотрены → evidence обновлён на `OBSERVED`.

Итоговое принятие — Mentor (RED).

## Границы

- В репозиторий не коммитим секреты, токены, личные URL с credentials.  
- Не меняем код калькулятора / skeleton вне Allowed Paths.  
