# Развёртывание и запуск

## Конфигурация

Настройки (`src/home/config.py`, класс `Settings`) читаются из переменных
окружения и файла `.env`:

| Переменная | Обязательна | По умолчанию | Описание |
|---|---|---|---|
| `SECRET_KEY` | да | — | Ключ подписи cookie-сессий |
| `DATABASE_URL` | да | — | URL PostgreSQL для asyncpg |
| `OIDC_ISSUER` | да | — | Issuer Keycloak |
| `OIDC_CLIENT_SECRET` | да | — | Секрет OIDC-клиента |
| `OIDC_CLIENT_ID` | нет | `home` | ID OIDC-клиента |
| `SESSION_HTTPS_ONLY` | нет | `false` | Cookie только по HTTPS |
| `TITLE` | нет | «Кабинет жителя» | Заголовок сервиса |
| `ALLOWED_ROLES` | нет | `["resident"]` | Допустимые роли |

`.env.example` содержит dev-значения; для локального запуска без Docker нужно
поднять `make dev` (PostgreSQL на `localhost:5432`, Keycloak на `auth.localhost`)
и выполнить `cp .env.example .env`.

## Локальный запуск

```bash
uv sync                                        # зависимости
uv run uvicorn home.main:app --reload          # сервис
uv run pytest                                  # тесты
uv run ruff check .                            # линтер
```

## Docker

`Dockerfile` — многостадийная сборка на `python:3.12-slim` с `uv`:

- зависимости ставятся из `uv.lock` без dev-группы;
- в runtime-образ копируются `.venv`, `alembic.ini` и `migrations`;
- процесс запускается от пользователя `app`, порт `8000`;
- `HEALTHCHECK` опрашивает `/health` каждые 30 с;
- команда: `uvicorn home.main:app --host 0.0.0.0 --port 8000 --proxy-headers
  --forwarded-allow-ips *`.

## Тесты

`tests/conftest.py` выставляет обязательные переменные окружения до импорта
приложения и создаёт `TestClient` с `follow_redirects=False`.
`tests/test_app.py` проверяет `/health` и редирект `/` на `/login`.

## Журнал изменений

[log.md](log.md)
