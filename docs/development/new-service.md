# Новый сервис

Краткий чек-лист из [README.md](../../README.md) корня.

1. Скопировать `services/home` (без `.venv`) в `services/<name>/`, переименовать пакет
   в `src/<name>/`.
2. Поправить `pyproject.toml`, `Dockerfile`, `config.py`, `migrations/env.py`,
   `.env.example`, `alembic.ini` и тесты.
3. Добавить сервис в `compose.yaml` (образ, переменные, `depends_on`) и при необходимости
   в `compose.dev.yaml` (bind mount, `--reload`, зависимости).
4. Добавить шаблон nginx в `infra/nginx/templates/<name>.conf.template` (и маршрут `/ws`,
   если нужен WebSocket).
5. Добавить клиент в realm `infra/keycloak/realm/yardsoft-realm.json` с относительными
   `redirectUris` `/auth/callback` и `/`, роли при необходимости; секрет клиента —
   в `.env.example` и `compose.yaml`.
6. Добавить БД и пользователя в `infra/postgres/init/01-databases.sql` (для dev) и
   описать создание БД на проде.
7. Добавить workflow `.github/workflows/<name>.yml` и при необходимости обновить
   список сервисов в `service.yml`/`compose-check.yml`.
8. Добавить имя в `SERVICES` в `Makefile`.
9. Описать сервис в `docs/services/` и завести его собственный `services/<name>/docs/`.

После добавления зависимостей — `make lock`, затем `make dev` и `make migrate-all`.
Проверки: `make lint`, `make test`, `docker compose config -q`.
