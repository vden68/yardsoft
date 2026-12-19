# Docker-образ и compose

## Образ (`Dockerfile`)

| Этап | Что делает |
|---|---|
| `builder` (`python:3.12-slim`, uv 0.13.6) | `uv sync --locked --no-dev --no-install-project` — слой зависимостей, пересобирается только при изменении `uv.lock` / `pyproject.toml`; затем `uv sync --locked --no-dev --no-editable` — установка пакета |
| итоговый (`python:3.12-slim`) | копируются только `.venv`, `alembic.ini` и `migrations/`; пользователь `app` (uid 1000); `PATH` дополнен `.venv/bin`, `PYTHONUNBUFFERED=1` |

- В образ не попадают `.venv`, `.env`, `tests` и кэши (`.dockerignore`).
- `EXPOSE 8000`.
- `HEALTHCHECK`: запрос `http://127.0.0.1:8000/health` каждые 30 с, таймаут 3 с, `start-period` 10 с.
- Команда запуска: `uvicorn office.main:app --host 0.0.0.0 --port 8000 --proxy-headers --forwarded-allow-ips *`.
  Заголовки `X-Forwarded-*` от nginx задают scheme и host запроса — по ним строятся адреса
  редиректов Keycloak ([architecture/auth.md](../architecture/auth.md)).
- Имя образа в compose: `${IMAGE_PREFIX:-ghcr.io/yardsoft/yardsoft}-office:${TAG:-latest}`;
  в CI образ публикуется как `ghcr.io/<владелец>/<репозиторий>-office` ([ci.md](ci.md)).

## compose

| Файл | Что задаёт для `office` |
|---|---|
| `compose.yaml` — база для прода и dev | `build: ./services/office`, `restart: unless-stopped`, `depends_on: keycloak`, переменные окружения из корневого `.env` ([configuration.md](../development/configuration.md)) |
| `compose.dev.yaml` — dev-надстройка | `restart: "no"`, ожидание готовности `postgres` и запуска `keycloak`; `PYTHONPATH=/app/src` (код из монтирования важнее пакета в образе); uvicorn с `--reload --reload-dir /app/src`; монтируются `src/` и `migrations/` |

Postgres в `compose.yaml` внешний (задаётся `DB_HOST`), в dev его добавляет `compose.dev.yaml`.
Контейнеры сервисов обращаются к Keycloak по `auth.${BASE_DOMAIN}` — для этого у nginx есть сетевой
алиас в `compose.yaml`.

## Команды

Из корня репозитория: `make dev` (сборка и запуск dev-стенда), `make build`, `make logs s=office`,
`make migrate s=office`, `make up` / `make down`. Для прода — `docker compose pull && docker compose up -d`,
затем миграции (`README.md` корня).
