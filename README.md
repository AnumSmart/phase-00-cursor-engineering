# phase-00-cursor-engineering

Репозиторий учебного проекта **PHASE 0 — Cursor Engineering**: воспроизводимый процесс
разработки с Cursor на минимальном типизированном Python-калькуляторе.

- **Дистрибутив:** `phase0-calculator`
- **Пакет:** `phase0_calculator`
- **CLI:** `phase0-calc`
- **Целевой релиз:** `v1.0.0`

## Статус

Канонический skeleton репозитория создан (P0-004): есть `pyproject.toml`, `src/phase0_calculator/`,
`tests/`, `.cursor/rules/`, `.github/`, `prompts/`, `examples/` и `docs/`.

Рабочий CLI `phase0-calc`, полноценные тесты и CI появятся по мере выполнения следующих Issues
(начиная с P0-007). Разделы «Что делает CLI», «Установка» (команда `phase0-calc`) и «Проверка»
ниже описывают **целевой** контракт продукта, а не уже гарантированное поведение после одного
только bootstrap. Пустые placeholders **не** считаются работающими capabilities.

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
| `modulo` | `phase0-calc modulo 10 3` | `1` |
| `abs-diff` | `phase0-calc abs-diff 3 10` | `7` |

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

После P0-004 можно установить пакет в editable-режиме (метаданные и package skeleton).  
Команда `phase0-calc` появится в **P0-007**; до этого её вызов будет ошибкой «команда не найдена».

Linux / macOS:

```bash
python3.14 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
# после P0-007:
# phase0-calc add 2 3
```

Windows PowerShell:

```powershell
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
# после P0-007:
# phase0-calc add 2 3
```

Целевой вывод CLI (после P0-007): `5`, exit code `0`.

## Проверка

```bash
python -m ruff check .
python -m ruff format --check .
python -m mypy src tests
python -m pytest -q
```

Каждая команда должна завершаться с exit code `0`. Те же проверки выполняются в CI на каждом PR.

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
