# P0-010 — Ask mode: путь `phase0-calc divide 10 2`

- **Planning ID:** P0-010
- **GitHub Issue:** https://github.com/AnumSmart/phase-00-cursor-engineering/issues/10
- **Дата (UTC):** 2026-12-29
- **Ветка:** `docs/010-ask-mode` → PR в `dev`
- **Зависимости:** P0-002 (#2), P0-007 (#7)
- **Класс делегирования:** GREEN
- **Режим упражнения:** **Ask** (не Agent). Ask не должен менять файлы.

## Зачем

Отличить объяснение Cursor от знания, сверенного с исходниками.

## Промпт для Ask

```text
Режим Ask. Не предлагай правки и не меняй файлы.
Объясни путь команды: phase0-calc divide 10 2
От разбора аргументов в cli.py через parse.py и operations.divide
до format_result и печати в stdout.
Укажи конкретные функции и что происходит при успехе (stdout, exit code).
```

Контекст: `cli.py`, `operations.py`, `parse.py`, `format.py`.

## Ответ Ask (сжато, без машинных путей)

Learner вставила ответ Ask 2026-12-29. Полный текст чата в Git не кладём.

Ask описал цепочку:

`main` → `_run` → `parse_operand("10")` / `parse_operand("2")` → `divide(10.0, 2.0)` → `_require_finite(5.0)` → `format_result(5.0)` → `print("5")` → `return 0`.

Успех по Ask: stdout `5`, stderr пусто, exit `0`.

## Путь по исходникам (сверено с кодом, не только с Ask)

1. Точка входа: `[project.scripts] phase0-calc = phase0_calculator.cli:main` в `pyproject.toml` (строки 20–21).
2. `cli.main` при запуске CLI берёт `sys.argv[1:]`. Для команды это `["divide", "10", "2"]`.
3. `cli._run` требует ровно 3 аргумента; иначе `ERROR: expected: <operation> <left> <right>`.
4. `OPERATIONS["divide"]` указывает на `operations.divide`.
5. `parse_operand("10")` → `10.0`; `parse_operand("2")` → `2.0`. Оба конечные.
6. `operations.divide(10.0, 2.0)`: правый операнд не 0, затем `10.0 / 2.0` → `5.0`, затем `_require_finite`.
7. `format_result(5.0)`: число конечное, не ноль, `is_integer()` → `"5"` без `.0`.
8. `main` печатает `5` в stdout и возвращает `0`.

Фактический прогон: `phase0-calc divide 10 2` → stdout `5`, stderr пусто, exit `0`.

## Сверка утверждений Ask с исходниками

| # | Утверждение Ask | Файл / место | Совпало? |
|---|---|---|---|
| 1 | Скрипт `phase0-calc` указывает на `phase0_calculator.cli:main` | `pyproject.toml` строки 20–21 | да |
| 2 | `main` без `argv` берёт `sys.argv[1:]`, для этой команды `["divide", "10", "2"]` | `src/phase0_calculator/cli.py` строки 23–24 | да |
| 3 | `_run` требует 3 аргумента, имя `divide` находится в `OPERATIONS` | `cli.py` строки 34–45 и 15–20 | да |
| 4 | `parse_operand("10")` и `parse_operand("2")` дают конечные `10.0` и `2.0` | `parse.py` строки 10–17 | да |
| 5 | `divide(10.0, 2.0)` не считает делитель нулём и возвращает `5.0` после `_require_finite` | `operations.py` строки 22–31 | да |
| 6 | `format_result(5.0)` возвращает `"5"` без `.0`, `main` печатает результат и возвращает `0` | `format.py` строки 10–16; `cli.py` строки 30–31 | да |

Неверные утверждения Ask: не найдены. Отклонять нечего: цитаты совпали с текущими файлами.

Замечание по форме ответа Ask: в чате были абсолютные пути машины. В Git их не записываем.

## git diff после Ask

Ожидание: код не изменён.  
Команда Learner: `git diff -- src tests`  
Actual: пустой вывод, код не изменён.

`git status` Learner: untracked только `docs/cursor/ask-mode-notes.md` и `docs/evidence/P0-010/`. Это разрешённые пути задачи, не правка калькулятора.

## Своё объяснение Learner (своими словами)

Путь `divide 10 2`: команда сначала читает три аргумента в `cli.py`. Числа `10` и `2` превращаются в `10.0` и `2.0`. `operations.divide` делит их и получает `5.0`. `format_result` делает из `5.0` строку `5` без `.0`. `main` печатает `5` и завершается с кодом `0`.

## Own Attempt

- [x] Запустила Ask с промптом выше (не Agent).
- [x] Сверила не меньше трёх утверждений Ask с исходниками.
- [x] Неверное не приняла.
- [x] Ask не менял файлы (`git diff -- src tests` пустой).
- [x] Могу объяснить путь divide своими словами.
