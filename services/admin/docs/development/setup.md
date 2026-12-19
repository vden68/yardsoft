# Локальный запуск

Все команды выполняются из корня репозитория, если не указано иное. Общий список — `make help`.

## Через Docker (основной способ)

```bash
make dev            # создаёт .env, собирает образы, поднимает postgres, keycloak, nginx и сервисы
make migrate-all    # применяет миграции всех сервисов (у admin пока нет ни одной)
make logs s=admin   # логи сервиса
make ps             # статус контейнеров
```

После запуска: http://admin.localhost, вход `dev-admin` / `dev` (роль `platform-admin`).
`*.localhost` браузеры направляют на 127.0.0.1, правка `/etc/hosts` не нужна.

В контейнер `admin` смонтированы `src/` и `migrations/`, uvicorn работает с `--reload` —
изменения кода применяются без пересборки. Что лежит вне монтирования, попадает в контейнер
только с пересборкой образа: после правки `pyproject.toml` нужны `make lock` и `make dev`.

Остановить: `make down`. Прод-конфигурация (внешний Postgres, без dev-надстройки) поднимается
командой `make up`.

## Без Docker

Нужен поднятый `make dev` (postgres на `localhost:5432`, Keycloak на `auth.localhost`) —
он занимает порт 80 и поддомен `admin.localhost`, поэтому локальный uvicorn доступен только
на `localhost:8000`. В каталоге `services/admin`:

```bash
cp .env.example .env
uv sync
uv run uvicorn admin.main:app --reload
```

Такой запуск годится для `/health`, `/ready` и отладки без входа: Keycloak отклонит `redirect_uri`
с `localhost:8000`, потому что в realm разрешены только адреса на `admin.<домен>`
([architecture/auth.md](../architecture/auth.md)). Вход проверяйте через nginx (`make dev`).

## Тесты и линтер

В каталоге `services/admin`:

```bash
uv run pytest -q
uv run ruff check . && uv run ruff format --check .
```

Сразу по всем сервисам — `make test`, `make lint`. Подробности — в [testing.md](testing.md).

## Переменные окружения

Список и источники значений — в [configuration.md](configuration.md).
