# phase-00-cursor-engineering

Репозиторий учебного проекта **PHASE 0 — Cursor Engineering**: воспроизводимый процесс
разработки с Cursor на минимальном типизированном Python-калькуляторе.

- **Дистрибутив:** `phase0-calculator`
- **Пакет:** `phase0_calculator`
- **CLI:** `phase0-calc`
- **Целевой релиз:** `v1.0.0`

## Статус

Канонический skeleton создан (P0-004). CLI `phase0-calc` реализует четыре базовые операции
(P0-007): `add`, `subtract`, `multiply`, `divide`.

Автотесты pytest добавлены в P0-008 (`tests/test_calculator.py`, `tests/test_cli.py`).
CI появится в P0-021. Команды `ruff` и `mypy` в разделе «Проверка» — целевой набор;
зелёный статус по ним не утверждается без отдельного прогона. Операции `modulo` и
`abs-diff` в CLI ещё не входят.

## Что делает CLI

```text
phase0-calc <operation> <left> <right>
```

| Операция | Пример | Результат |
|---|---|---|
| `add` | `phase0-calc add 2 3` | `5` |
| `subtract` | `phase0-calc subtract 10 4` | `6` |
| `multiply` | `phase0-calc multiply 6 7` | `42` |
| `divide` | `phase0-calc divide 10 4` | `2.5` |

Правила:

- ровно два конечных числовых операнда, разбираемых как `float`;
- `nan`, `inf`, `-inf`, некорректные числа и неизвестные операции отклоняются;
- целый результат печатается без `.0`, дробный — в компактном представлении;
- успех: число в stdout, пустой stderr, exit code `0`;
- ошибка ввода или вычисления (включая деление на ноль): `ERROR: ...` в stderr, exit code `2`,
  без traceback;
- никакого вычисления выражений, доступа к файлам, shell-команд и сетевых вызовов.

Состав операций расширяется только отдельными Issues; базовые четыре — `add`, `subtract`,
`multiply`, `divide`.

## Установка

Linux / macOS:

```bash
python3.14 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
phase0-calc add 2 3
```

Windows PowerShell:

```powershell
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
phase0-calc add 2 3
```

Ожидаемый вывод: `5`, exit code `0`.

## Проверка

```bash
python -m ruff check .
python -m ruff format --check .
python -m mypy src tests
python -m pytest -q
```

После P0-008 команда `python -m pytest -q` должна завершаться с exit code `0`.
Остальные команды из списка и CI относятся к более поздним Issues.

## Структура

```text
phase-00-cursor-engineering/
├── .cursor/rules/          # переносимые правила проекта для Cursor
├── .github/                # шаблоны Issue/PR и CI workflow
├── prompts/                # библиотека ограниченных промптов
├── examples/               # безопасные примеры использования
├── docs/cursor/            # заметки по режимам Cursor
├── docs/evidence/          # долговременные доказательства задач
├── src/phase0_calculator/  # доменная логика и CLI
├── tests/                  # pytest
├── AGENTS.md               # инструкции для AI-агентов
├── README.md
└── pyproject.toml
```

После P0-004 перечисленные каталоги (кроме `AGENTS.md` — Issue P0-015) присутствуют как каркас.
`.cursor/skills/` **не** создаётся до P0-018 SUPPORTED. Наличие папки не равно «функция уже
проверена и работает».

## Как мы работаем

- `main` — только принятые релизы; `dev` — интеграционная ветка.
- Рабочие ветки: `feature/<issue>-<slug>`, `fix/<issue>-<slug>`, `docs/<issue>-<slug>`,
  `challenge/<issue>-<slug>`.
- Обычные Pull Requests направляются в `dev`.
- Изменение проходит review и разрешённый merge; прямые push в `main` и `dev` не используются.
- `Approved != Done`: статус `Done` ставится после принятых доказательств.
- `UNKNOWN != PASS`: непроверенный результат не считается пройденным.
- Доказательства хранятся в Issue, Pull Request, CI и `docs/evidence/`.

## Задачи и доска

- Issues: <https://github.com/AnumSmart/phase-00-cursor-engineering/issues>
- Developer Board: <https://github.com/users/AnumSmart/projects/3>

## Границы проекта

Вне области: SQL, FastAPI, Redis, брокеры сообщений, RAG, LLM API, GUI, production-инфраструктура,
секреты и credentials. Проект не запускает пользовательский ввод как код и не обращается к сети.
