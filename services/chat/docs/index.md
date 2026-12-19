# Документация сервиса chat

Сервис **chat** — чат посёлка: веб-интерфейс и WebSocket-рассылка сообщений между
подключёнными жителями. Доступ имеют пользователи с ролями `resident` и `board`
(аутентификация через Keycloak/OIDC).

## Назначение и границы

- Приём и рассылка сообщений в реальном времени через WebSocket `/ws`.
- Вход и выход пользователей через OIDC-провайдер (Keycloak).
- HTTP-эндпоинты для страницы чата и проверок работоспособности.
- Хранение сообщений в БД пока не реализовано: рассылка идёт только «здесь и сейчас»
  через in-memory `Hub` (см. [architecture/overview.md](architecture/overview.md)).

## Быстрый старт

```bash
uv sync                 # зависимости
uv run pytest           # тесты
uv run ruff check .     # линтер
```

Локальный запуск без Docker:

```bash
cp .env.example .env
uv run uvicorn chat.main:app --reload
```

Требуется поднятая инфраструктура (`make dev` из корня репозитория: PostgreSQL на
`localhost:5432` и Keycloak на `auth.localhost`). Адрес сервиса в dev:
`http://chat.localhost`.

## Разделы

- **[architecture](architecture/index.md)** — устройство сервиса, модули и поток данных.
- **[api](api/index.md)** — HTTP-эндпоинты и WebSocket-протокол.
- **[ui](ui/index.md)** — шаблоны, статика и поведение страницы чата.
- **[auth](auth/index.md)** — вход через Keycloak/OIDC, сессии и проверка ролей.
- **[data](data/index.md)** — база данных, SQLAlchemy и миграции Alembic.
- **[operations](operations/index.md)** — конфигурация, Docker и эксплуатация.

## Файлы документации

| Раздел | Индекс | Журнал изменений | Документы |
|---|---|---|---|
| architecture | [index.md](architecture/index.md) | [log.md](architecture/log.md) | [overview.md](architecture/overview.md) |
| api | [index.md](api/index.md) | [log.md](api/log.md) | [rest.md](api/rest.md), [websocket.md](api/websocket.md) |
| ui | [index.md](ui/index.md) | [log.md](ui/log.md) | [pages.md](ui/pages.md) |
| auth | [index.md](auth/index.md) | [log.md](auth/log.md) | [oidc.md](auth/oidc.md) |
| data | [index.md](data/index.md) | [log.md](data/log.md) | [storage.md](data/storage.md) |
| operations | [index.md](operations/index.md) | [log.md](operations/log.md) | [configuration.md](operations/configuration.md), [deployment.md](operations/deployment.md) |

Журнал изменений документации всего сервиса — [log.md](log.md).
