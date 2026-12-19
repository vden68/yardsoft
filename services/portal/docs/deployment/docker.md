# Образ и compose

## Dockerfile

Многоэтапная сборка (`services/portal/Dockerfile`):

1. **builder** — `python:3.12-slim` + `uv 0.13.6`; `uv sync --locked --no-dev --no-install-project`
   отдельным слоем (пересобирается только при смене `uv.lock`/`pyproject.toml`), затем копирование
   кода и `uv sync --locked --no-dev --no-editable`.
2. **runtime** — `python:3.12-slim`, пользователь `app` (uid 1000), копируются `.venv`,
   `alembic.ini` и `migrations/`.

Запуск: `uvicorn portal.main:app --host 0.0.0.0 --port 8000 --proxy-headers --forwarded-allow-ips *`.
Порт 8000; `HEALTHCHECK` каждые 30 с запрашивает `http://127.0.0.1:8000/health` ([api/health.md](../api/health.md)).

## compose.yaml (база, прод)

Сервис `portal`:

| Параметр | Значение |
|---|---|
| `build` | `./services/portal` |
| `image` | `${IMAGE_PREFIX:-ghcr.io/yardsoft/yardsoft}-portal:${TAG:-latest}` |
| `restart` | `unless-stopped` |
| `DATABASE_URL` | `postgresql+asyncpg://portal:${PORTAL_DB_PASSWORD}@${DB_HOST}:${DB_PORT:-5432}/portal` |
| `PUBLIC_URL` | `${PUBLIC_SCHEME}://portal.${BASE_DOMAIN}` |
| `HOME_URL` | `${PUBLIC_SCHEME}://home.${BASE_DOMAIN}` |
| `ALLOW_INDEXING` | `${PORTAL_ALLOW_INDEXING:-false}` |

`SECRET_KEY` и `OIDC_*` сервису не нужны. Postgres в базовой конфигурации внешний; nginx
зависит от `portal` ([nginx.md](nginx.md)).

## compose.dev.yaml (dev)

Надстройка для `make dev`: `restart: "no"`, ждёт здоровый `postgres`, `PYTHONPATH=/app/src`,
uvicorn с `--reload --reload-dir /app/src`, монтирует `services/portal/src` и
`services/portal/migrations` в `/app/src` и `/app/migrations`.

## Сборка и запуск вручную

```bash
docker build -t portal services/portal
docker compose up -d --build portal
```

Обновление зависимостей: `make lock`, затем пересборка образа (`make dev` или `make build`).
