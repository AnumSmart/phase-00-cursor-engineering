# P0-004 — Bootstrap канонического skeleton

- **Planning ID:** P0-004
- **GitHub Issue:** https://github.com/AnumSmart/phase-00-cursor-engineering/issues/4
- **Дата (UTC):** 2026-12-11
- **Ветка:** `feature/004-canonical-skeleton` → PR в `dev`
- **Зависимость:** P0-003 (#3) — merge в `dev` (PR #35)
- **Класс делегирования:** YELLOW — нужен Own Attempt; AC/PASS утверждает Mentor

## Зачем

Нужен общий каркас репозитория, чтобы дальше делать ограниченные задачи.  
Skills заранее не создаём — это изображало бы неподтверждённую поддержку.

## Что должно быть (контракт)

`README.md`, `pyproject.toml`, `.github/`, `.cursor/rules/`, `prompts/`, `examples/`,
`docs/cursor/`, `docs/evidence/`, `src/phase0_calculator/`, `tests/`.

**Не создавать:** `.cursor/skills/` до P0-018 SUPPORTED.  
**Не утверждать:** что пустые placeholders уже работают.

## Проверка структуры

| Путь | Ожидание | Факт |
|---|---|---|
| `README.md` | Обновлён честно под skeleton | Есть; статус/установка без ложного «CLI уже работает» |
| `pyproject.toml` | Метаданные `phase0-calculator` 1.0.0; `setuptools.build_meta`; Python `>=3.14,<3.15`; extra `dev` | Есть; без `[project.scripts]` до P0-007 |
| `.github/` | Каталог есть | Есть + README: шаблоны/CI позже |
| `.cursor/rules/` | Project rule(s) | Есть `phase0-skeleton.mdc` |
| `.cursor/skills/` | Отсутствует | Отсутствует |
| `prompts/` | Каталог-заглушка | Есть |
| `examples/` | Каталог-заглушка | Есть |
| `docs/cursor/` | Есть | Есть (из P0-002/P0-003) |
| `docs/evidence/` | Есть | Есть (+ эта папка P0-004) |
| `src/phase0_calculator/` | Package skeleton | `__init__.py`, `py.typed` |
| `tests/` | Каталог есть | Есть (`.gitkeep`) |
| `AGENTS.md` | Не в Allowed Paths P0-004 | Не создавали (P0-015) |

## Честные ограничения

- `phase0-calc` ещё нет — это P0-007.
- Тесты/CI/шаблоны Issue-PR — более поздние Issues.
- Пустые `prompts/`, `examples/`, `tests/` ≠ готовые capabilities.

## Own Attempt (заполняет ученик)

- [x] Просмотрела структуру каталогов и pyproject.toml.
- [x] Понимаю: skeleton ≠ рабочий CLI; .cursor/skills/ не создаём до P0-018.
- [x] Режимы Cursor: Agent
- [x] Приняла от Agent: каркас каталогов, pyproject.toml, evidence
- [x] Отклонила / изменила: не создавала Skills; по review заменён hatchling → setuptools, сужен requires-python
