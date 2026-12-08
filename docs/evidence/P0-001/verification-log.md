# P0-001 — Журнал проверок

Дата (UTC): 2026-12-08  
Issue: https://github.com/AnumSmart/phase-00-cursor-engineering/issues/1  
Ветка: `docs/001-environment-baseline` в репозитории `phase-00-cursor-engineering`

Команды запускались на машине ученика.  
Секреты и полные пути к домашней папке пользователя сюда не записывали.

## Проверки окружения

| № | Команда / действие | Что ожидали | Что получили | Результат |
|---|---|---|---|---|
| 1 | PowerShell: сведения об ОС | Понятное имя Windows | Windows 10 Корпоративная LTSC, 10.0.19044, 64-бит | Успех |
| 2 | `py -3.14 --version` | Python 3.14.x | `Python 3.14.3` | Код выхода 0 |
| 3 | `py -3.14 -c "import sys,platform; print(sys.version); print(platform.platform())"` | Версия и платформа | `3.14.3 ...` и `Windows-10-10.0.19044-SP0` | Код выхода 0 |
| 4 | `python --version` без активированного venv | Может не найтись | Команда не найдена | Не найдено |
| 5 | `git --version` | Git для Windows | `git version 2.49.0.windows.1` | Код выхода 0 |
| 6 | Чтение версии Cursor из `product.json` | Стабильная сборка | `3.33.23`, commit `2e11a476…`, `stable` | Успех |
| 7 | `$PSVersionTable.PSVersion` | Версия PowerShell | `5.1.19041.7844` | Успех |
| 8 | `git ls-remote --heads origin` | Видны удалённые ветки | Есть `main` и `dev` | Код выхода 0 |
| 9 | `gh` | Проверка доп. утилиты | Команда не найдена | Не найдено |
| 10 | `git fetch origin` + ветка `docs/001-environment-baseline` от `origin/dev` | Ветка создана | Ветка создана, дерево было чистым до файлов evidence | Код выхода 0 |

## Проверки возможностей Cursor

| Возможность | Проверяли сейчас? | Что записали в матрицу |
|---|---|---|
| Agent | Да — сессия Agent выполняла команды | `AVAILABLE` |
| Terminal Permissions | Да — терминал вернул вывод | `AVAILABLE` |
| Context Selection | Да — использовали открытый/прикреплённый контекст | `AVAILABLE` |
| Git Integration (через CLI) | Да — fetch / checkout / status | `AVAILABLE` (CLI) |
| Ask / Plan / Debug | Нет полного упражнения | `UNKNOWN` |
| Rules / Skills / Prompt Engineering | В репозитории ещё нет нужных артефактов / не проверяли | `UNKNOWN` |
| Diff Review (окно diff в Cursor) | Не делали | `UNKNOWN` |

## Проверка границ задачи

- В Git для этой Issue должны попасть только файлы из `docs/evidence/P0-001/`.
- Папку `.cursor/skills/` не создавали.
- Пароли, токены, User Rules и переписку чата в репозиторий не клали.
