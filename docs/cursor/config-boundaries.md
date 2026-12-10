# Границы конфигурации Cursor / Git

Краткий указатель.

Полная allow/deny matrix (project-controlled / user-local / forbidden):

→ [`docs/evidence/P0-003/allow-deny-matrix.md`](../evidence/P0-003/allow-deny-matrix.md)

**В Git:** `AGENTS.md`, `.cursor/rules/`, `prompts/`, `examples/`, `src/`, `tests/`, проектная docs.  
**Не в Git:** User Rules, локальные permissions, абсолютные пути машины, chat history.  
**Forbidden:** credentials, tokens, `.env` с секретами, secret-bearing MCP, ключи.

Security boundary утверждает Mentor (RED).
