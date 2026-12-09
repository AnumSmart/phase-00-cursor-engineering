# P0-002 — Маршруты возможностей Cursor (NEW / REFRESH / VERIFY)

- **Planning ID:** P0-002
- **GitHub Issue:** https://github.com/AnumSmart/phase-00-cursor-engineering/issues/2
- **Дата (UTC):** 2026-12-09
- **Ветка:** `docs/002-capability-routing` → PR в `dev`
- **Зависимость:** P0-001 (#1) — evidence в `docs/evidence/P0-001/`, merge в `dev` (PR #33)
- **Класс делегирования:** RED — итоговый routing утверждает Mentor, не Cursor

## Зачем эта задача

В P0-001 мы записали, **есть ли** возможность.  
В P0-002 назначаем, **что с ней делать дальше**:

| Маршрут | Простыми словами |
|---|---|
| `NEW` | Учимся с нуля |
| `REFRESH` | Когда-то умели, нужно освежить |
| `VERIFY` | Уже можно проверить здесь и сейчас по evidence |
| `VERIFY-PENDING` | Полную проверку честно откладываем на более поздний Issue |

`VERIFY-PENDING` и `UNKNOWN` — **не PASS**.

Skills помечаем `N/A` **только** если доказано `UNSUPPORTED`. Сейчас этого нет.

## Таблица маршрутов (предложение Learner → решение Mentor)

| Capability | Availability (из P0-001) | Предлагаемый маршрут | Observed evidence | Почему так | Решение Mentor |
|---|---|---|---|---|---|
| Ask | `UNKNOWN` | `VERIFY-PENDING` | В P0-001 режим Ask не включали | Практическая проверка — Issue P0-010 | _ожидает Mentor_ |
| Plan | `UNKNOWN` | `VERIFY-PENDING` | Plan end-to-end не запускали | Практическая проверка — Issue P0-011 | _ожидает Mentor_ |
| Agent | `AVAILABLE` | `VERIFY` | P0-001: Agent создавал файлы и запускал команды | Есть наблюдаемое использование на этой машине | _ожидает Mentor_ |
| Debug | `UNKNOWN` | `VERIFY-PENDING` | Debug Mode не запускали | Практическая проверка — Issue P0-013 | _ожидает Mentor_ |
| Context Selection | `AVAILABLE` | `VERIFY` | P0-001: использовали README, терминал, Issue | Контекст реально передавался в сессию | _ожидает Mentor_ |
| Rules | `UNKNOWN` | `VERIFY-PENDING` | В репозитории ещё нет `.cursor/rules/` | Repo-dependent: сначала bootstrap/rules (P0-004, P0-016) | _ожидает Mentor_ |
| Skills | `UNKNOWN` | `VERIFY-PENDING` | Проектный Skill не создавали; `UNSUPPORTED` не доказан | Не `N/A`. Проверка — Issue P0-018 | _ожидает Mentor_ |
| Prompt Engineering | `UNKNOWN` | `VERIFY-PENDING` | Нет `prompts/` и отдельного упражнения | Repo-dependent: P0-014 / P0-017 | _ожидает Mentor_ |
| Terminal Permissions | `AVAILABLE` | `VERIFY` | P0-001: команды в терминале выполнялись | Базовое использование подтверждено; углубление — P0-020 | _ожидает Mentor_ |
| Diff Review | `UNKNOWN` | `VERIFY-PENDING` | Diff UI Cursor специально не разбирали | Практика — Issue P0-009 | _ожидает Mentor_ |
| Git Integration | `AVAILABLE` (CLI) / `UNKNOWN` (UI) | `VERIFY-PENDING` | CLI: fetch/checkout/status ок; кнопки Git в Cursor не проверяли | Полный Cursor Git UI ещё не верифицирован; не объявляем PASS | _ожидает Mentor_ |

### Сводка маршрутов

| Маршрут | Capabilities |
|---|---|
| `VERIFY` | Agent, Context Selection, Terminal Permissions |
| `VERIFY-PENDING` | Ask, Plan, Debug, Rules, Skills, Prompt Engineering, Diff Review, Git Integration |
| `NEW` | — (пока нет) |
| `REFRESH` | — (пока нет) |
| `N/A` (Skills) | — не применяется |

## Честные ограничения

- Ни один `VERIFY-PENDING` не помечен как PASS.
- Repo-dependent пункты без нужных файлов репозитория не объявлены пройденными.
- Колонка **Решение Mentor** пустая до review (RED).
- При VERIFY FAIL Mentor может назначить `REFRESH` или `NEW` — это решение Mentor.

## Own Attempt (заполняет ученик)

- [v] Прочитала таблицу маршрутов и согласна с логикой.
- [v] Понимаю: VERIFY-PENDING ≠ PASS; Skills не N/A без UNSUPPORTED.
- [v] Режимы Cursor для этой задачи: Agent
- [v] Приняла от Agent: черновик маршрутов на основе P0-001 + файлы evidence
- [v] Отклонила / изменила: не запускала Ask/Plan/Debug «для галочки»; не ставила PASS на repo-dependent пункты
- [v] Мои правки к маршрутам (если есть): нет