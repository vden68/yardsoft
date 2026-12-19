# Конфигурация

Настройки описаны в `src/chat/config.py` (`pydantic-settings`), читаются из
переменных окружения и файла `.env` (`extra="ignore"`, кэшируются через
`@lru_cache`).

| Параметр | Переменная | По умолчанию | Обязателен | Назначение |
|---|---|---|---|---|
| `title` | `TITLE` | `Чат посёлка` | нет | Заголовок приложения и шаблонов |
| `allowed_roles` | `ALLOWED_ROLES` | `["resident", "board"]` | нет | Роли, которым разрешён доступ |
| `secret_key` | `SECRET_KEY` | — | да | Ключ подписи cookie-сессии |
| `session_https_only` | `SESSION_HTTPS_ONLY` | `false` | нет | Флаг `https_only` для cookie сессии |
| `database_url` | `DATABASE_URL` | — | да | URL PostgreSQL для asyncpg |
| `oidc_issuer` | `OIDC_ISSUER` | — | да | Базовый URL realm Keycloak |
| `oidc_client_id` | `OIDC_CLIENT_ID` | `chat` | нет | ID клиента Keycloak |
| `oidc_client_secret` | `OIDC_CLIENT_SECRET` | — | да | Секрет клиента Keycloak |

## Пример `.env`

```dotenv
SECRET_KEY=dev-chat-secret
DATABASE_URL=postgresql+asyncpg://chat:chat@localhost:5432/chat
OIDC_ISSUER=http://auth.localhost/realms/yardsoft
OIDC_CLIENT_ID=chat
OIDC_CLIENT_SECRET=dev-chat-client-secret
```

Настройки считываются при импорте приложения, поэтому окружение должно быть
задано до импорта `chat.main` (см. `tests/conftest.py`).

В production для cookie сессии следует включать `SESSION_HTTPS_ONLY=true`.

## Документация

- [index.md](index.md) — индекс раздела.
- [log.md](log.md) — журнал изменений.
- [deployment.md](deployment.md) — запуск и развёртывание.
