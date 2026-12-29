# Ask mode — заметка

P0-010: Ask объясняет код, **не меняет файлы**.

Упражнение: путь `phase0-calc divide 10 2` через `cli.py` → `parse.py` → `operations.divide` → `format.py` → stdout.

Проверка: минимум три утверждения Ask сверить с исходниками. Неверное не принимать. После Ask `git diff` по коду должен быть пустым.

Evidence: [`docs/evidence/P0-010/`](../evidence/P0-010/).
