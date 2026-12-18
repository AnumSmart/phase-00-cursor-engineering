# P0-005 — Developer Board: контракт и проверка

- **Planning ID:** P0-005
- **GitHub Issue:** https://github.com/AnumSmart/phase-00-cursor-engineering/issues/5
- **Дата первого evidence (UTC):** 2026-12-14
- **Дата осмотра Board Learner (UTC):** 2026-12-18
- **Ветка:** `docs/005-developer-board` → PR в `dev`
- **Зависимость:** P0-004 (#4) — merge PR #37 в `dev` (`8ff1eb7`)
- **Класс делегирования:** RED — итоговое «Board ок» утверждает Mentor
- **Board (из README):** https://github.com/users/AnumSmart/projects/3

## Зачем

Без доски нельзя честно вести 28 Issues: непонятно, кто на каком статусе и какие полномочия.

Board — **внешняя** настройка GitHub Project, не код репозитория.  
В Git только evidence в `docs/evidence/P0-005/`.

## Контракт

### 8 статусов (Status)

1. Backlog  
2. Ready  
3. In Progress  
4. In Review  
5. Changes Requested  
6. Approved  
7. Done  
8. Blocked  

### 4 обязательных поля

| Поле | Назначение |
|---|---|
| Phase Milestone | Фаза курса M0–M7 |
| Work Type | Тип работы (Assessment, Bootstrap, Governance, …) |
| Delegation | Класс делегирования (например RED / YELLOW) |
| Priority | Приоритет (P0 / P1 / …) |

### Milestones M0–M7

Значения M0–M7 доступны для назначения задачам.

### Правило Approved ≠ Done

- **Approved** — review/разрешение есть.  
- **Done** — только после принятых доказательств и авторизованного завершения.

## История доступа

| Дата | Факт |
|---|---|
| 2026-12-14 | URL README → 404; задача временно Blocked; эскалация Mentor |
| 2026-12-18 | Learner получила доступ / нашла Board; полный осмотр статусов, полей, M0–M7 |

## Чеклист проверки (после осмотра Board)

| # | Требование | Expected | Actual | Статус |
|---|---|---|---|---|
| 1 | Все 8 статусов есть на Board | Backlog…Blocked | Learner подтвердила: все 8 статусов на месте (осмотр 2026-12-18) | `OBSERVED` |
| 2 | Поле Phase Milestone | Есть, можно назначить | Learner подтвердила при осмотре Board | `OBSERVED` |
| 3 | Поле Work Type | Есть, можно назначить | Learner подтвердила при осмотре Board | `OBSERVED` |
| 4 | Поле Delegation | Есть, можно назначить | Learner подтвердила при осмотре Board | `OBSERVED` |
| 5 | Поле Priority | Есть, можно назначить | Learner подтвердила при осмотре Board | `OBSERVED` |
| 6 | M0–M7 доступны | Можно выбрать M0…M7 | Learner подтвердила при осмотре Board | `OBSERVED` |
| 7 | Approved→Done | Не авто без evidence/решения | Learner подтвердила: Approved ≠ Done; авто-перехода нет | `OBSERVED` |
| 8 | Ссылка на Board | Рабочий доступ | После эскалации Board открывается; осмотр выполнен 2026-12-18 (ранее 404 на projects/3) | `OBSERVED` |

Финальное принятие evidence — Mentor (RED). `OBSERVED` Learner ≠ автоматический PASS курса без review.

## Own Attempt (заполняет ученик)

- [x] Открыла Board и сверила статусы/поля с контрактом.
- [x] Понимаю: Approved ≠ Done; Board не заменяется кодом в PR; UNKNOWN ≠ PASS.
- [x] Режимы Cursor: Agent
- [x] Приняла от Agent: шаблоны evidence; фиксация 404→Blocked; обновление после осмотра
- [x] Отклонила / изменила: не ставила OBSERVED, пока был 404
- [x] Что сделала руками на GitHub: сначала 404; после доступа Mentor осмотрела все статусы, поля, M0–M7 (2026-12-18)
