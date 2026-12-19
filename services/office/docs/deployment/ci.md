# CI (GitHub Actions)

`.github/workflows/office.yml` вызывает переиспользуемый workflow `.github/workflows/service.yml`
с параметром `service: office`.

Запуск: push в `main` и pull_request при изменении `services/office/**` (включая `docs/`),
`ruff.toml`, `.github/workflows/office.yml`, `.github/workflows/service.yml`.

| Job | Шаги |
|---|---|
| `test` | checkout → `astral-sh/setup-uv` (uv 0.13.6, кэш по `uv.lock`) → `uv sync --locked` → `uv run ruff check .` → `uv run ruff format --check .` → `uv run pytest`; рабочий каталог `services/office` |
| `image` (после успешного `test`) | вход в GHCR (только `main`) → теги `sha-<хеш коммита>` и `latest` (только для ветки по умолчанию) → `docker/build-push-action` с контекстом `services/office`; публикация только на `main`, кэш слоёв в GitHub Actions |

Права (`permissions`): `contents: read`, `packages: write` — публикация образа в GHCR.

Теги образа: `ghcr.io/<владелец>/<репозиторий>-office:sha-<хеш>` и `:latest`. В compose образ
подключается через `IMAGE_PREFIX` и `TAG` ([docker.md](docker.md)).

Локальный аналог проверок перед push — `make lint` и `make test` из корня репозитория.
Конфигурация compose и nginx проверяется отдельным workflow ([nginx.md](nginx.md)).
