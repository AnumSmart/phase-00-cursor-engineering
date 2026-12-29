# P0-010 — Журнал проверок

Дата (UTC): 2026-12-29  
Issue: https://github.com/AnumSmart/phase-00-cursor-engineering/issues/10  
Ветка: `docs/010-ask-mode`

## Prerequisites

| Проверка | Ожидание | Факт | Результат |
|---|---|---|---|
| P0-002 в `dev` | routing есть | evidence P0-002 в репозитории | OK |
| P0-007 в `dev` | CLI есть | `phase0-calc` работает | OK |
| P0-009 в `dev` | предыдущий PR влит | merge PR #42 (`6384f5b`) | OK |
| Allowed Paths | `docs/evidence/P0-010/`, `docs/cursor/` | черновик только там | OK |

## Git и исходники (до Ask)

| Команда | Actual |
|---|---|
| `git branch --show-current` | `docs/010-ask-mode` |
| база | `origin/dev` = `6384f5b` (merge PR #42) |
| `git status` | untracked только `docs/cursor/ask-mode-notes.md` и `docs/evidence/P0-010/` |
| `git diff -- src tests` | пусто |
| `git diff --stat -- src tests pyproject.toml` | пусто |
| `python -m pytest -q` | `20 passed`, exit 0 |

## CLI факт

| Команда | Expected | Actual | Exit |
|---|---|---|---|
| `phase0-calc divide 10 2` | stdout `5`, пустой stderr | stdout `5`, stderr пусто | 0 |

## Ask (ответ Learner, 2026-12-29)

| Проверка | Expected | Actual | Результат |
|---|---|---|---|
| Ответ Ask про путь `divide 10 2` | объяснение от CLI до stdout | Learner вставила полный разбор: `main` → `_run` → `parse_operand` → `divide` → `format_result` → stdout `5`, exit `0` | записано |
| ≥ 3 утверждения сверены с исходниками | совпадение с файлами | 6 утверждений сверены в `ask-exercise.md` | все `да` |
| Неверные утверждения | не принимать | расхождений с исходниками нет | отклонять нечего |
| `git diff -- src tests` (терминал Learner) | пусто | пустой вывод | OK |
| `git status` (терминал Learner) | код не изменён | untracked только `docs/cursor/ask-mode-notes.md` и `docs/evidence/P0-010/` | OK |

Own Attempt в `ask-exercise.md` отмечен Learner (`[x]`).  
Своё объяснение пути в том же файле пока пустое (`______________________`) — этот пункт AC остаётся `UNKNOWN`, не PASS, пока Learner не запишет объяснение своими словами.