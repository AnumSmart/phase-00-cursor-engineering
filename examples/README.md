# examples/

Безопасные примеры CLI. Без секретов, без путей файловой системы, без сети.

## Базовые операции

```text
phase0-calc add 2 3        → 5
phase0-calc subtract 10 4  → 6
phase0-calc multiply 6 7   → 42
phase0-calc divide 10 4    → 2.5
phase0-calc divide 1 2     → 0.5
```

## Ошибки (stderr `ERROR: ...`, exit code 2)

```text
phase0-calc divide 10 0
phase0-calc modulo 10 3
phase0-calc add nan 1
phase0-calc add inf 1
```

Полный контракт — в корневом `README.md`.
