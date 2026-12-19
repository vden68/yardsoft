# Путь запроса

## Маршрутизация nginx

Внешний запрос приходит на nginx (`infra/nginx/templates/`) и по заголовку `Host`
направляется в нужный контейнер:

| Адрес | Назначение |
|---|---|
| `portal.<домен>` | сервис `portal` |
| `<домен>`, `www.<домен>` | 301-редирект на `portal.<домен>` |
| `admin.<домен>` | сервис `admin` (дополнительно allowlist IP) |
| `home.<домен>` | сервис `home` |
| `office.<домен>` | сервис `office` |
| `chat.<домен>` | сервис `chat`; путь `/ws` — WebSocket с `Upgrade` |
| `auth.<домен>` | Keycloak |
| неизвестный `Host` | соединение закрывается (444) |

Проксирование выполняется через общий сниппет `infra/nginx/snippets/proxy.conf`:
передаются `Host`, `X-Real-IP`, `X-Forwarded-For`, `X-Forwarded-Proto`, `X-Forwarded-Host`,
`X-Forwarded-Port`. Схема для редиректов вычисляется в `default.conf.template` из
`X-Forwarded-Proto` TLS-терминатора перед nginx (иначе берётся схема самого nginx).

Подробнее — [deployment/nginx.md](../deployment/nginx.md).

## Вход через Keycloak

1. Пользователь открывает защищённую страницу сервиса.
2. Без сессии сервис перенаправляет на `/login`.
3. `/login` отправляет в Keycloak (OIDC Authorization Code + PKCE S256) с относительным
   `redirect_uri` клиента сервиса.
4. Keycloak возвращает на `/auth/callback`; сервис обменивает код на токены, сохраняет
   пользователя и `id_token` в сессии и проверяет роль (`allowed_roles` в `config.py`).
5. Пользователь без разрешённой роли получает 403 «Недостаточно прав».
6. `/logout` очищает сессию и ведёт на `end_session_endpoint` Keycloak.

Клиенты Keycloak (`admin`, `home`, `office`, `chat`) имеют относительные `redirectUris`
(`/auth/callback`, `/`), поэтому вход работает только через поддомен сервиса
`<name>.<домен>`. Issuer токена — `PUBLIC_SCHEME://auth.<BASE_DOMAIN>/realms/yardsoft`;
сервисы ходят к Keycloak по тому же адресу, что и браузер.

## WebSocket в chat

`chat` обслуживает `/ws`: nginx проксирует его с заголовками `Upgrade: websocket`
и `Connection: upgrade` и таймаутом чтения 1 час. Проверка аутентификации и ролей
в WebSocket повторяется вручную в `chat/routers/ws.py` (аноним — редирект/отказ,
чужая роль — 403). Рассылка сообщений пока идёт через in-memory `Hub` процесса.

## База данных

Каждый сервис подключается к своей БД PostgreSQL через `DATABASE_URL`:
`postgresql+asyncpg://<user>:<password>@<DB_HOST>:<DB_PORT>/<service>`. В dev базы
и пользователей создаёт `infra/postgres/init/01-databases.sql`; на проде они создаются
вручную на внешнем Postgres. Миграции применяются Alembic (`make migrate-all`).
