# Локальный запуск

## Быстрый старт

Из корня репозитория:

```bash
make dev           # создаст .env, соберёт и поднимет postgres, keycloak, nginx и сервисы
make migrate-all   # применить миграции всех сервисов
make help          # остальные команды
```

`*.localhost` браузеры сами направляют на 127.0.0.1, правка `/etc/hosts` не нужна.
Адреса сервисов — `<service>.localhost`, консоль Keycloak — http://auth.localhost/admin
(`admin` / `admin` в dev). Тестовые пользователи описаны в
[deployment/keycloak.md](../deployment/keycloak.md) и [README.md](../../README.md).

Код сервисов смонтирован в контейнеры (`src/` и `migrations/`), uvicorn перезапускается
при изменениях; после правки `pyproject.toml` нужны `make lock` и `make dev`.

## Команды Makefile

| Команда | Действие |
|---|---|
| `make env` | создать `.env` из `.env.example`, если его нет |
| `make dev` | поднять всё для разработки (`compose.yaml` + `compose.dev.yaml`, `--build`) |
| `make up` / `make down` | прод-конфигурация compose (внешний Postgres) |
| `make logs s=home` | логи сервиса |
| `make ps` / `make build` | состояние контейнеров / сборка образов |
| `make migrate s=home` / `make migrate-all` | применить миграции сервиса / всех сервисов |
| `make revision s=admin m="create settings"` | автогенерация миграции по моделям |
| `make test` | `pytest` во всех сервисах (БД и Keycloak не нужны) |
| `make lint` | `ruff check` и `ruff format --check` во всех сервисах |
| `make lock` | `uv lock` во всех сервисах |

## Запуск сервиса без Docker

Внутри `services/<name>/`:

```bash
uv sync
cp .env.example .env
uv run uvicorn <name>.main:app --reload
```

Нужны доступные PostgreSQL и Keycloak (поднятая инфраструктура `make dev`), а также
обязательные переменные окружения: без `SECRET_KEY`, `DATABASE_URL`, `OIDC_*` при импорте
возникает `ValidationError`.

## Тесты и линтер

```bash
cd services/<name>
uv run pytest -q
uv run pytest tests/test_app.py::test_health    # один тест
uv run ruff check . && uv run ruff format --check .
```

Тесты используют `TestClient` без БД и Keycloak; порогов покрытия нет.
