# Keycloak

Keycloak — единая точка входа (SSO, OIDC) для защищённых сервисов. В compose используется
образ `quay.io/keycloak/keycloak:26.0`, внешний адрес — `${PUBLIC_SCHEME}://auth.${BASE_DOMAIN}`,
внутри — порт 8080 за nginx.

## Realm и файлы

- `infra/keycloak/realm/yardsoft-realm.json` — realm `yardsoft`: клиенты, роли и настройки.
- `infra/keycloak/dev/yardsoft-users-0.json` — тестовые пользователи, монтируется только
  в dev (`compose.dev.yaml`).
- Клиенты: `admin`, `home`, `office`, `chat` (confidential, Authorization Code + PKCE,
  относительные `redirectUris` `/auth/callback` и `/`), а также `portal` без Keycloak.
- Роли realm: `platform-admin`, `board`, `resident`.

Секреты клиентов (`ADMIN_OIDC_SECRET`, `HOME_OIDC_SECRET`, `OFFICE_OIDC_SECRET`,
`CHAT_OIDC_SECRET`) передаются в контейнер Keycloak и подставляются при импорте realm;
они же задаются сервисам как `OIDC_CLIENT_SECRET`.

## Issuer и поддомены

Сервисы получают `OIDC_ISSUER=${PUBLIC_SCHEME}://auth.${BASE_DOMAIN}/realms/yardsoft`.
Чтобы issuer токена совпадал у браузера и сервисов, nginx добавляет контейнерам сетевой
алиас `auth.${BASE_DOMAIN}` — сервисы обращаются к Keycloak по тому же адресу, что и
браузер. Клиенты используют относительные `redirect_uri`, поэтому вход работает только
через поддомен сервиса `<name>.<домен>`.

## Dev-пользователи

Пароль у всех `dev`:

| Пользователь | Роли | Использование |
|---|---|---|
| `dev-admin` | `platform-admin` | `admin` |
| `chairman` | `board`, `resident` | `office`, `chat` |
| `resident` | `resident` | `home`, `chat` |

Консоль Keycloak: http://auth.localhost/admin (`admin` / `admin` из `.env`).

## Импорт realm

Realm и dev-пользователи импортируются только при первом запуске Keycloak (признак —
данные в БД `keycloak`). Правки в `infra/keycloak/` существующий стенд не увидят:
на работающем стенде изменения вносятся в консоли и экспортируются обратно в
`infra/keycloak/realm/`, а для чистого импорта нужно пересоздать БД `keycloak`/том Postgres.
