# P0-004 — Журнал проверок

Дата (UTC): 2026-12-11  
Issue: https://github.com/AnumSmart/phase-00-cursor-engineering/issues/4  
Ветка: `feature/004-canonical-skeleton`

## Prerequisites

| Проверка | Ожидание | Факт | Результат |
|---|---|---|---|
| P0-003 в `dev` | Dependency закрыта | `origin/dev` содержит merge PR #35 (`884a243`) | OK |
| Allowed Paths | README, pyproject, .github, .cursor/rules, prompts, examples, docs, src, tests, evidence P0-004 | Изменения только там | OK |
| Нет `.cursor/skills/` | Не создавать | Каталог отсутствует | OK |

## Task-specific

| # | Действие | Ожидание | Факт | Результат |
|---|---|---|---|---|
| 1 | Список корневых путей skeleton | Совпадает с контрактом Issue | См. `skeleton-verification.md` | OK |
| 2 | Проверка skills | `.cursor/skills/` нет | Нет | OK |
| 3 | Нет фиктивного «всё работает» | README/placeholders честные | CLI отложен до P0-007; README обновлён | OK |
| 4 | `python -m pip install -e ".[dev]"` | Пакет ставится через `setuptools.build_meta`; CLI может отсутствовать | Успех после правки review; import `__version__==1.0.0`; `phase0-calc` отсутствует | OK |
| 5 | `pyproject.toml` build-system / requires-python | `setuptools.build_meta`; `>=3.14,<3.15` | Соответствует §5 спецификации (после review fix) | OK |

## Editable install probe

Команда (в активированном venv):

```powershell
python -m pip install -e ".[dev]"
```

| Ожидание | Actual | Exit |
|---|---|---|
| Установка `phase0-calculator` без ошибки | `Successfully installed ... phase0-calculator-1.0.0 ...` | 0 |
| `import phase0_calculator` → версия | `1.0.0` | 0 |
| `phase0-calc` пока не обязан существовать | `phase0-calc not found` (ожидаемо до P0-007) | n/a |

## Границы

- Секреты и machine paths не добавлялись.
- Полная реализация калькулятора не делалась (P0-007).
