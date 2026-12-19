# Конфигурация

## Корневой `.env`

Корневой `.env` используется только Docker Compose; шаблон — `.env.example`.
`make env` создаёт `.env` из шаблона. На проде заменяются домен, схема, хост БД и все
пароли/секреты.

| Переменная | Назначение |
|---|---|
| `BASE_DOMAIN` | базовый домен; поддомены `<service>.<BASE_DOMAIN>` |
| `PUBLIC_SCHEME` | схема для внешних адресов (`http` в dev, `https` на проде) |
| `SESSION_HTTPS_ONLY` | cookie сессии только по HTTPS (на проде `true`) |
| `HTTP_PORT` | порт nginx на хосте (default 80) |
| `IMAGE_PREFIX`, `TAG` | образы `<IMAGE_PREFIX>-<service>:<TAG>` |
| `DB_HOST`, `DB_PORT` | адрес внешнего Postgres (в dev — `postgres`) |
| `ADMIN_ACCESS_FILE` | файл allowlist IP для `admin.<домен>` |
| `KEYCLOAK_ADMIN`, `KEYCLOAK_ADMIN_PASSWORD`, `KEYCLOAK_DB_PASSWORD` | админ и БД Keycloak |
| `<SVC>_SECRET_KEY` | секрет сессии сервиса (`ADMIN`, `HOME`, `OFFICE`, `CHAT`) |
| `<SVC>_DB_PASSWORD` | пароль пользователя БД сервиса (`ADMIN`, `HOME`, `OFFICE`, `CHAT`, `PORTAL`) |
| `<SVC>_OIDC_SECRET` | секрет OIDC-клиента (`ADMIN`, `HOME`, `OFFICE`, `CHAT`) |
| `PORTAL_ALLOW_INDEXING` | открыть индексацию `portal` (только на проде `true`) |

## Настройки сервисов

Внутри сервиса настройки описаны классом `Settings` в `src/<name>/config.py` и
читаются из переменных окружения при импорте модуля. Обязательные поля без значений —
`SECRET_KEY`, `DATABASE_URL`, `OIDC_*` — приводят к `ValidationError` при импорте.
Полный набор переменных сервиса — в `services/<name>/.env.example`, значения в
`compose.yaml` подставляются из корневого `.env`.

Ключевые поля:

- `DATABASE_URL` — строка `postgresql+asyncpg://<user>:<password>@<host>:<port>/<db>`;
- `OIDC_ISSUER` — `${PUBLIC_SCHEME}://auth.${BASE_DOMAIN}/realms/yardsoft`;
- `OIDC_CLIENT_ID`, `OIDC_CLIENT_SECRET` — клиент Keycloak сервиса;
- `SESSION_HTTPS_ONLY` — флаг secure-cookie;
- `PUBLIC_URL`, `HOME_URL`, `ALLOW_INDEXING` — у `portal`.
