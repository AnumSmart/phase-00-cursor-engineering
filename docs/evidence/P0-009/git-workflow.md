# P0-009 — Local Git and Diff Review

- **Planning ID:** P0-009
- **GitHub Issue:** https://github.com/AnumSmart/phase-00-cursor-engineering/issues/9
- **Дата первого прохода (UTC):** 2026-12-27
- **Дата правки по review (UTC):** 2026-12-28
- **Ветка:** `fix/009-error-message` → PR в `dev`
- **База:** `origin/dev` после merge P0-008 (PR #41, `b701409`)
- **Зависимость:** P0-007 (#7)
- **Класс делегирования:** YELLOW

## Зачем

До Agent нужно уметь: branch, status, diff, stage, commit, self-review.

## Bounded изменение (после review PR #42)

Спецификация §4 фиксирует тексты `ERROR: division by zero`, `non-finite number`, `expected: …`. Их вернули.

Улучшен только текст, которого нет в этой цитате §4:

| Файл | Было | Стало |
|---|---|---|
| `cli.py` | `unknown operation: {name}` | `unknown operation: {name}; allowed: add, subtract, multiply, divide` |

Арифметика не менялась. `division by zero` / `non-finite number` / `expected: <operation> <left> <right>` совпадают со спецификацией.

## Git-команды Learner (фактический вывод, 2026-12-27)

Источник: терминал Learner в `phase-00-cursor-engineering`.

```text
git branch --show-current
→ fix/009-error-message

git status
→ On branch fix/009-error-message
→ Changes not staged: cli.py, operations.py, parse.py, tests/test_calculator.py
→ Untracked: docs/evidence/P0-009/
→ no changes added to commit

git diff
→ только строки сообщений; формул left + right / divide нет

git add src/phase0_calculator tests/test_calculator.py docs/evidence/P0-009

git status
→ Changes to be committed: 6 files (evidence + src + test)

git diff --cached
→ bounded diff без арифметики
```

Первый commit: `9e862e6` `fix: clarify calculator error messages without changing arithmetic`  
Автор: Ирина

После review база PR исправлена на `dev`. Этот файл обновлён: исходные тексты §4 возвращены; evidence дописан фактическими командами.

## Own Attempt (заполняет ученик)

- [x] Сама выполнила branch / status / diff / stage; commit попросила сделать после self-review.
- [x] В diff нет чужих файлов и нет изменения арифметики.
- [x] Режимы Cursor: Agent
- [x] Приняла от Agent: bounded правка + evidence; по review вернула тексты §4
- [x] Отклонила / изменила: не меняла формулы; не оставляла тексты, противоречащие §4
