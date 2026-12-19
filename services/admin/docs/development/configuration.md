# Конфигурация

`src/admin/config.py`: класс `Settings` (pydantic-settings) читает переменные окружения и файл `.env`
в каталоге запуска (`env_file=".env"`, неизвестные переменные игнорируются). `get_settings()`
кэширует результат (`lru_cache`) и вызывается при импорте модулей, поэтому настройки задаются
до старта приложения: без обязательной переменной импорт падает с `ValidationError`.

## Переменные `Settings`

| Переменная | Поле | Обязательна | По умолчанию | Назначение |
|---|---|---|---|---|
| `SECRET_KEY` | `secret_key` | да | — | ключ подписи cookie сессии |
| `DATABASE_URL` | `database_url` | да | — | URL SQLAlchemy: `postgresql+asyncpg://user:password@host:5432/admin` |
| `OIDC_ISSUER` | `oidc_issuer` | да | — | issuer Keycloak: `<scheme>://auth.<домен>/realms/yardsoft` |
| `OIDC_CLIENT_SECRET` | `oidc_client_secret` | да | — | секрет клиента `admin` в realm |
| `OIDC_CLIENT_ID` | `oidc_client_id` | нет | `admin` | client ID в realm |
| `TITLE` | `title` | нет | «Администрирование платформы» | заголовок вкладки и текст бренда в navbar |
| `ALLOWED_ROLES` | `allowed_roles` | нет | `["platform-admin"]` | роли, которым открыт сервис; в переменной — JSON-список |
| `SESSION_HTTPS_ONLY` | `session_https_only` | нет | `false` | флаг `secure` у cookie сессии; на проде `true` |

Кто какие переменные читает:

- `main.py` — `title`, `secret_key`, `session_https_only`;
- `auth.py` — `oidc_*`, `allowed_roles`;
- `db.py`, `migrations/env.py` — `database_url`;
- `templating.py` — `title`.

## Откуда берутся значения

| Среда | Источник |
|---|---|
| Docker / compose | блок `environment` сервиса `admin` в `compose.yaml` и общий `x-service-env`; значения подставляются из корневого `.env`: `ADMIN_SECRET_KEY`, `ADMIN_DB_PASSWORD`, `ADMIN_OIDC_SECRET`, `PUBLIC_SCHEME`, `BASE_DOMAIN`, `SESSION_HTTPS_ONLY`, `DB_HOST`, `DB_PORT` |
| Без Docker | `services/admin/.env` (копия `.env.example`) |
| Тесты | `tests/conftest.py` задаёт `SECRET_KEY`, `DATABASE_URL`, `OIDC_ISSUER`, `OIDC_CLIENT_SECRET` через `os.environ.setdefault` до импорта приложения |

Корневой `.env` — только для compose; `.env` сервиса в образ не попадает (`.dockerignore`).

## `.env.example` сервиса

```dotenv
SECRET_KEY=dev-admin-secret
DATABASE_URL=postgresql+asyncpg://admin:admin@localhost:5432/admin
OIDC_ISSUER=http://auth.localhost/realms/yardsoft
OIDC_CLIENT_ID=admin
OIDC_CLIENT_SECRET=dev-admin-client-secret
```

Значения соответствуют dev-стенду: база `admin` с пользователем `admin` (`infra/postgres/init/01-databases.sql`),
секрет клиента — `ADMIN_OIDC_SECRET` из корневого `.env.example`. Для прода — свои значения
в корневом `.env` (раздел «Прод» в `README.md` корня).
