# phase-00-cursor-engineering

> PHASE 0 программы **Middle Python Engineer → Production AI Engineer**  
> **Статус:** проектная документация, реализация не подтверждена  
> **Демонстрационный продукт:** `phase0-calculator` · **CLI:** `phase0-calc` · **Целевой релиз:** `v1.0.0`

## Назначение проекта

PHASE 0 формирует и проверяет **переносимую инженерную инфраструктуру работы с Cursor (Cursor Engineering)** на небольшом Python-проекте. Калькулятор нужен как практический испытательный стенд, а не как основная учебная цель.

Результат должен доказать, что инженер может самостоятельно пройти цикл:

```text
GitHub Issue → Own Attempt → Cursor Ask / Plan / Agent / Debug
→ bounded implementation → diff review → local tests
→ Pull Request → CI → Senior Review → authorized merge
→ evidence → Evidence Gate → Release Gate → GitHub Release
```

Cursor помогает разработчику, но не заменяет инженерное мышление и не принимает решения наставника.

**Документы:**

- [`PHASE_0_SPECIFICATION.md`](PHASE_0_SPECIFICATION.md) — единый исполнительный контракт (Execution Contract).
- [`BACKLOG_INDEX.md`](BACKLOG_INDEX.md) — индекс 28 задач (Issues), распределённых по 8 этапам (Milestones).
- `P0-001.md`–`P0-028.md` — полные задания для GitHub Developer Board; после импорта ссылки заменяются реальными GitHub Issue links.
- `AI_ENGINEER_MASTER_LEARNING_PLAN_V2.2_FINAL.md` — вышестоящий нормативный Master Plan.

**Приоритет:** Master Plan → утверждённая Phase Specification → Issue → PR/implementation. Настоящий README является точкой входа, а не вторым источником нормативных требований.

## Демонстрационная CLI-логика

Канонические имена:

| Объект              | Имя                           |
| ------------------- | ----------------------------- |
| GitHub repository   | `phase-00-cursor-engineering` |
| Python distribution | `phase0-calculator`           |
| Python package      | `phase0_calculator`           |
| CLI command         | `phase0-calc`                 |

После реализации P0-007 калькулятор должен поддерживать четыре базовые операции:

```console
$ phase0-calc add 2 3
5
$ phase0-calc subtract 10 4
6
$ phase0-calc multiply 6 7
42
$ phase0-calc divide 10 4
2.5
```

Контракт:

- Ровно два конечных числовых операнда типа `float` и одна поддерживаемая операция.
- Целочисленный результат выводится без `.0`; дробный результат — в компактном представлении.
- Успех: stdout с числом, пустой stderr, exit code `0`.
- Ошибка аргумента или вычисления, включая деление на ноль: предсказуемое `ERROR: ...` в stderr, exit code `2`.
- `nan`, `inf`, неизвестные операции и некорректные числа отклоняются.
- Нет вычисления произвольных выражений, сетевых вызовов или запуска команд из пользовательского ввода.

Позднее Learner добавляет `modulo` в P0-012 и `abs-diff` в P0-023. P0-013 и P0-025 используют **отдельные контролируемые дефекты**, которые предоставляет Mentor; они не являются допустимым поведением базового калькулятора.

## Целевая структура репозитория

```text
phase-00-cursor-engineering/
├── .cursor/
│   └── rules/
│       ├── 00-project.mdc
│       ├── 10-scope.mdc
│       └── 20-tests.mdc
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/ci.yml
├── prompts/
│   ├── understand.md
│   ├── plan.md
│   ├── implement.md
│   ├── debug.md
│   └── review.md
├── examples/
├── docs/
│   ├── cursor/
│   └── evidence/
├── src/phase0_calculator/
│   ├── __init__.py
│   ├── __main__.py
│   ├── calculator.py
│   ├── cli.py
│   └── errors.py
├── tests/
│   ├── test_calculator.py
│   └── test_cli.py
├── AGENTS.md
├── README.md
├── PHASE_0_SPECIFICATION.md
├── BACKLOG_INDEX.md
└── pyproject.toml
```

**Условная возможность:** `.cursor/skills/bounded-change/SKILL.md` добавляется только после P0-018 и доказанной поддержки установленной версией Cursor. `UNKNOWN` не означает `SUPPORTED`; доказанное `UNSUPPORTED` допускает документированное `N/A`.

## Предварительные требования (Prerequisites)

- Python 3.14 — предлагаемый runtime baseline; конкретная версия и версии dev-инструментов фиксируются в утверждённом `pyproject.toml`.
- Git и доступ к GitHub.
- Локальная установка Cursor; фактические версия, режимы и возможности определяются в P0-001/P0-002.
- Отдельные production credentials, база данных, контейнеры, сеть для работы CLI или специальное оборудование **не нужны**.

Репозиторий и GitHub Project пока не считаются созданными только на основании этой документации.

## Установка и запуск (после реализации)

### Linux / macOS

```bash
git clone <REPOSITORY_URL> phase-00-cursor-engineering
cd phase-00-cursor-engineering
python3.14 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
phase0-calc add 2 3
```

### Windows PowerShell

```powershell
git clone <REPOSITORY_URL> phase-00-cursor-engineering
Set-Location phase-00-cursor-engineering
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
phase0-calc add 2 3
```

`<REPOSITORY_URL>` — заполнитель до создания/подтверждения реального GitHub repository. Команды описывают **ожидаемый** процесс, а не результаты уже проведённых тестов.

## Локальная проверка (Verification)

```bash
python -m ruff check .
python -m ruff format --check .
python -m mypy src tests
python -m pytest -q
```

После настройки ожидается exit code `0` для каждой команды. P0-021 переносит эти проверки в CI с тремя обязательными заданиями (jobs): `lint`, `type-check`, `unit-tests`. Неуспешные или неисполненные проверки нельзя представлять как PASS.

## Обучение Cursor

| Возможность         | Проверяемый навык                                                                |
| ------------------- | -------------------------------------------------------------------------------- |
| Ask                 | Объяснить существующий код без изменений                                         |
| Plan                | Предложить ограниченный план, затрагиваемые файлы, тесты и Non-Goals             |
| Agent               | Выполнить разрешённое изменение и проверить diff                                 |
| Debug               | Воспроизвести дефект, сделать Own Attempt, проверить гипотезу и исправление      |
| Context Engineering | Выбрать минимально достаточный контекст, исключить лишние и чувствительные файлы |
| Prompt Engineering  | Задать Goal, Scope, Allowed Paths, Non-Goals, Verification и Stop Conditions     |
| Rules / AGENTS.md   | Применить project-controlled инструкции без конфликтов                           |
| Skills              | Использовать `bounded-change` только при доказанной поддержке                    |
| Terminal / Git      | Проверить команды, diff, branch, commits и PR                                    |

Для каждой возможности используется маршрут **NEW / REFRESH / VERIFY**. До появления repository может быть назначен `VERIFY-PENDING`, но не фиктивный PASS. При неуспешном VERIFY инженер возвращается к REFRESH или NEW.

### Границы делегирования (Delegation Classes)

- **GREEN:** механические преобразования, поиск, форматирование, boilerplate.
- **YELLOW:** реализация, отладка и проектирование после самостоятельной попытки (Own Attempt) с обязательной проверкой результата.
- **RED:** утверждение Acceptance Criteria, границы безопасности, достаточности evidence, окончательной причины дефекта, PR, Gates и release. Решение принимает Mentor.

Cursor не получает RED-полномочия. Использование Cursor раскрывается в PR: mode, цель, существенный контекст, принятые/отклонённые предложения и объяснение.

## Project-controlled и user-local конфигурация

В Git хранятся переносимые инструкции `AGENTS.md`, `.cursor/rules/`, prompts, безопасные examples, GitHub templates, CI, код и тесты.

В Git **не попадают** Cursor authentication, tokens, credentials, User Rules, локальные permission preferences, machine-specific paths, chat history и secret-bearing MCP configuration. Секреты нельзя передавать и через prompts/evidence.

Переносимый слой должен отделяться от специфики калькулятора. Например, `10-scope.mdc`, `20-tests.mdc`, prompt templates, Issue/PR contracts и модель evidence не должны требовать именно `phase0_calculator`.

## Developer Board и Pull Request workflow

**Структура:** 28 Leaf Issues, 8 Milestones, 0 Parent Issues. Подробная карта находится в [`BACKLOG_INDEX.md`](BACKLOG_INDEX.md).

- `dev` — интеграционная ветка; `main` — только принятые releases.
- Рабочие ветки: `feature/<issue>-<slug>`, `fix/<issue>-<slug>`, `challenge/<issue>-<slug>`, `docs/<issue>-<slug>`.
- Обычные PR направляются в `dev`.
- Статусы Board: `Backlog`, `Ready`, `In Progress`, `In Review`, `Changes Requested`, `Approved`, `Done`, `Blocked`.
- Mentor утверждает критерии, проверяет PR и разрешает merge; Learner выполняет разрешённый merge.
- **`Approved != Done`.** `Changes Requested` используется только при реальных замечаниях.
- Assessment и Gate Issues могут закрываться с принятым evidence без code PR, если отслеживаемые файлы не изменялись.
- **Исключение — P0-001:** его результат (матрица окружения и возможностей Cursor) хранится в репозитории как `docs/evidence/P0-001/`, поэтому финал работы — `docs`-PR в `dev`; для этого Issue `PR expectation = Yes`.

## Evidence, контрольное испытание и Gates

- **Issue:** Goal, Acceptance Criteria и Expected Evidence.
- **PR:** реализация, actual verification, Cursor Usage и Senior Review.
- **CI:** автоматические детерминированные результаты.
- **`docs/evidence/`:** долговременные подтверждения, где они необходимы.

Допустимые состояния evidence: **PASS / FAIL / UNKNOWN**. **`UNKNOWN != PASS`.**

**P0-025 Intentional Challenge:** Mentor предоставляет контролируемый дефект обработки отрицательного аргумента CLI с зафиксированным `challenge_base_sha`. Learner самостоятельно формулирует гипотезу, выбирает контекст и режим Cursor, выполняет ограниченное исправление, добавляет regression test и объясняет root cause. Challenge не считается пройденным только потому, что Cursor сообщил об успехе.

**P0-026 Evidence Gate:** только после `P0-001`–`P0-025 = Done`. Mentor проверяет Product, Python Engineering, AI Engineering, Delivery и Understanding. Любой обязательный FAIL/UNKNOWN блокирует release.

**P0-027 Release Gate:** после Evidence Gate PASS фиксируется exact accepted `dev` SHA и создаётся `release/v1.0.0` из него. Проверяются CI, тесты, clean checkout, безопасность, AI quality, recovery, Known Limitations, Rollback и Release Notes. Непроверенные изменения в candidate запрещены.

**P0-028:** единственный canonical Release Issue. После разрешения Mentor Learner публикует GitHub Release `v1.0.0`, проверяет tag/SHA и только затем закрывает Issue. PHASE 1 открывается лишь после обоих PASS Gates, публикации Release и `P0-028 = Done`.

## Доказательство повторного использования (Reusability Proof)

- P0-012 добавляет `modulo` через bounded Plan/Agent workflow.
- P0-023 добавляет `abs-diff` через полный Issue → PR → CI → Senior Review workflow.
- P0-023 должен показать, что переносимые `AGENTS.md`, `.cursor/rules/`, prompts и GitHub templates **не изменялись в feature PR**. Реальный дефект инфраструктуры исправляется отдельным согласованным Issue.
- P0-024 доказывает воспроизводимость из нового clean checkout.

**PHASE 0 успешна не тогда, когда просто работает калькулятор или существует `.cursor/`, а когда другой инженер может воспроизвести управляемый процесс изменения проекта и подтвердить результат evidence.**

## Статус и ограничения

Это проектный README для GitHub-репозитория `phase-00-cursor-engineering`. Он не утверждает существование репозитория, успешные тесты, настроенный Cursor, завершённые Issues или закрытые Gates. `PHASE_0_SPECIFICATION.md` пока требует Mentor approval до перевода Issues из `Backlog` в `Ready`.
