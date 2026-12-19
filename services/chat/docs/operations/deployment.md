# Развёртывание и эксплуатация

## Запуск

Локально:

```bash
uv run uvicorn chat.main:app --reload
```

Docker-образ (`Dockerfile`, multi-stage, `uv`):

- сборка зависимостей по `uv.lock` (`uv sync --locked --no-dev --no-editable`);
- runtime-образ на `python:3.12-slim`, пользователь `app` (uid 1000);
- в образ копируются `.venv`, `alembic.ini` и `migrations`;
- порт `8000`;
- команда запуска: `uvicorn chat.main:app --host 0.0.0.0 --port 8000 --proxy-headers --forwarded-allow-ips *`.

## Проверки работоспособности

- `HEALTHCHECK` Dockerfile раз в 30 с запрашивает `http://127.0.0.1:8000/health`.
- `/health` — liveness без внешних зависимостей.
- `/ready` — readiness с проверкой БД (`SELECT 1`), `503` при недоступности.
- Подробности — [api/rest.md](../api/rest.md).

## Миграции

Alembic-миграции в образ не применяются автоматически; их запускают отдельно
(из корня репозитория: `make migrate s=chat`). Подробнее — [data/storage.md](../data/storage.md).

## Масштабирование

Рассылка WebSocket-сообщений (`src/chat/hub.py`) выполняется в памяти процесса:
при нескольких репликах каждый под видит только своих клиентов. Для
горизонтального масштабирования (Kubernetes) нужно заменить `Hub` на реализацию
через Redis pub/sub с тем же интерфейсом `connect / disconnect / broadcast`.

## Документация

- [index.md](index.md) — индекс раздела.
- [log.md](log.md) — журнал изменений.
- [configuration.md](configuration.md) — переменные окружения.
