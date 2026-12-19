# Docker Compose

## Файлы

- `compose.yaml` — базовая конфигурация (прод и dev): сервисы `admin`, `home`, `office`,
  `chat`, `portal`, а также `keycloak` и `nginx`.
- `compose.dev.yaml` — dev-надстройка: контейнер `postgres`, bind mount кода,
  `--reload`, тестовые пользователи Keycloak и открытый доступ к `admin`.
- `Makefile` — команды поверх compose: `DEV := docker compose -f compose.yaml -f compose.dev.yaml`.

## Сервисы

| Сервис compose | Образ | Примечание |
|---|---|---|
| `admin` | `${IMAGE_PREFIX:-ghcr.io/yardsoft/yardsoft}-admin:${TAG:-latest}` | роль `platform-admin`, allowlist IP |
| `home` | `...-home:${TAG:-latest}` | роль `resident` |
| `office` | `...-office:${TAG:-latest}` | роль `board` |
| `chat` | `...-chat:${TAG:-latest}` | роль `resident`, `board`; WebSocket `/ws` |
| `portal` | `...-portal:${TAG:-latest}` | без Keycloak, публичный |
| `keycloak` | `quay.io/keycloak/keycloak:26.0` | `start --import-realm`, БД `keycloak` |
| `nginx` | `nginx:1.27-alpine` | порт `${HTTP_PORT:-80}`, шаблоны из `infra/nginx` |

Сервисы `admin`, `home`, `office`, `chat` подключаются к Keycloak (`depends_on`) и получают
общие переменные `OIDC_ISSUER` и `SESSION_HTTPS_ONLY`, а также `SECRET_KEY`,
`DATABASE_URL` и `OIDC_CLIENT_SECRET` из корневого `.env`.

## Dev-режим

`make dev` собирает образы и поднимает `compose.yaml` + `compose.dev.yaml`:

- добавляется `postgres:17-alpine` с портом `5432` и healthcheck; init-скрипты из
  `infra/postgres/init/` создают БД и пользователей;
- в `admin`, `home`, `office`, `chat`, `portal` монтируются `src/` и `migrations/`,
  uvicorn запускается с `--reload` и `PYTHONPATH=/app/src`;
- Keycloak запускается как `start-dev` и дополнительно монтирует
  `infra/keycloak/dev/yardsoft-users-0.json` с тестовыми пользователями;
- `nginx` и `keycloak` имеют `restart: "no"`, сервисы ждут здоровый `postgres`.

Миграции после первого старта: `make migrate-all`.

## Прод-режим

`docker compose pull && docker compose up -d` использует только `compose.yaml`.
Postgres внешний — задаётся через `DB_HOST` / `DB_PORT`; БД и пользователи создаются
заранее вручную (см. [postgres.md](postgres.md)). TLS терминируется перед nginx или
настраивается в `infra/nginx`; после запуска для каждого сервиса выполняется
`docker compose exec <service> alembic upgrade head`.

После правки `pyproject.toml` нужны `make lock` и `make dev`: в контейнеры
монтируются только `src/` и `migrations/`.
