# CI

## portal.yml

`.github/workflows/portal.yml` — отдельный workflow сервиса. Запускается на `push` в `main` и на
`pull_request`, только при изменении `services/portal/**`, `ruff.toml` или workflow-файлов.
Вызывает переиспользуемый `.github/workflows/service.yml` с `service: portal`.

## service.yml

Два задания:

1. **test** (в `services/portal`): `uv sync --locked`, `uv run ruff check .`,
   `uv run ruff format --check .`, `uv run pytest`. База и Keycloak не требуются.
2. **image** (после `test`): сборка `services/portal`, теги `sha-<...>` и `latest`
   (default branch). Push в GHCR (`ghcr.io/<repo>-portal`) только на `main`.

## Проверка compose и nginx

Отдельный workflow `compose-check.yml` проверяет конфигурацию compose и nginx, подставляя
`portal` в `--add-host` для разрешения имени контейнера при валидации.

## Что проверять локально перед PR

```bash
cd services/portal
uv run ruff check . && uv run ruff format --check . && uv run pytest -q
```

Или `make lint && make test` из корня репозитория.
