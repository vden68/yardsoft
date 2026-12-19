# Развёртывание

Инфраструктура платформы: Docker Compose, nginx, Keycloak, PostgreSQL и CI.

## Файлы

| Файл | Содержание |
|---|---|
| [compose.md](compose.md) | `compose.yaml` и `compose.dev.yaml`, сервисы, образы, тома |
| [nginx.md](nginx.md) | шаблоны виртуальных серверов, поддомены, proxy, allowlist admin |
| [keycloak.md](keycloak.md) | realm `yardsoft`, клиенты, роли, dev-пользователи, импорт realm |
| [postgres.md](postgres.md) | БД в dev и на проде, пользователи и пароли |
| [ci.md](ci.md) | GitHub Actions: lint, test, образ в GHCR, проверка compose/nginx |

Журнал изменений раздела — [log.md](log.md).
