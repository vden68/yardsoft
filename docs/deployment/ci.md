# CI (GitHub Actions)

## Workflow сервисов

Для каждого сервиса (`admin`, `home`, `office`, `chat`, `portal`) есть свой workflow
`.github/workflows/<service>.yml`. Он запускается на push в `main` и на pull request
при изменениях в `services/<service>/**`, `ruff.toml` и workflow-файлах и вызывает
reusable-workflow `.github/workflows/service.yml` с `service: <name>`.

`service.yml` выполняет два job'а:

1. `test` — в `services/<service>`: `uv sync --locked`, `uv run ruff check .`,
   `uv run ruff format --check .`, `uv run pytest`.
2. `image` (после `test`) — сборка Docker-образа из `services/<service>` через
   `docker/build-push-action`, кэш в GitHub Actions. На push в `main` образ
   публикуется в GHCR с тегами `sha` и `latest`; имя — `ghcr.io/<owner>/<repo>-<service>`.
   На pull request образ собирается, но не пушится.

## Проверка инфраструктуры

`.github/workflows/compose-check.yml` запускается при изменениях в `compose*.yaml`,
`.env.example`, `infra/**` и себе. Шаги:

- `cp .env.example .env`;
- `docker compose config -q` и `docker compose -f compose.yaml -f compose.dev.yaml config -q`;
- `nginx -t` в контейнере `nginx:1.27-alpine` с подстановкой `BASE_DOMAIN=localhost`,
  шаблонами и сниппетами из `infra/nginx` и dev-allowlist.

## Локальные проверки

Перед push те же проверки можно выполнить из корня: `make test`, `make lint`,
`make lock` (обновление `uv.lock` во всех сервисах).
