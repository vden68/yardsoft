# Локальный запуск

Все команды выполняются из корня репозитория, если не указано иное. Общий список — `make help`.

## Через Docker (основной способ)

```bash
make dev            # создаёт .env, собирает образы, поднимает postgres, keycloak, nginx и сервисы
make migrate-all    # применяет миграции всех сервисов (у portal пока нет ни одной)
make logs s=portal  # логи сервиса
make ps             # статус контейнеров
```

После запуска: http://portal.localhost (без входа). `localhost` и `www.localhost` перенаправляются
на `portal.localhost` ([deployment/nginx.md](../deployment/nginx.md)). `*.localhost` браузеры
направляют на 127.0.0.1, правка `/etc/hosts` не нужна.

В контейнер `portal` смонтированы `src/` и `migrations/`, uvicorn работает с `--reload` —
изменения кода применяются без пересборки. Что лежит вне монтирования, попадает в контейнер
только с пересборкой образа: после правки `pyproject.toml` нужны `make lock` и `make dev`.

Остановить: `make down`. Прод-конфигурация (внешний Postgres, без dev-надстройки) поднимается
командой `make up`.

## Без Docker

Нужен поднятый `make dev` (postgres на `localhost:5432`) — он занимает порт 80 и поддомен
`portal.localhost`, поэтому локальный uvicorn доступен на `localhost:8000`. В каталоге
`services/portal`:

```bash
cp .env.example .env
uv sync
uv run uvicorn portal.main:app --reload
```

Вход не нужен, поэтому локальный запуск годится и для страниц, и для SEO-маршрутов; индексация
по умолчанию выключена (`ALLOW_INDEXING=false`).

## Тесты и линтер

В каталоге `services/portal`:

```bash
uv run pytest -q
uv run ruff check . && uv run ruff format --check .
```

Сразу по всем сервисам — `make test`, `make lint`. Подробности — в [testing.md](testing.md).

## Переменные окружения

Список и источники значений — в [configuration.md](configuration.md).
