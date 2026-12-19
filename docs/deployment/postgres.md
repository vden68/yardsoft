# PostgreSQL

Каждый сервис платформы и Keycloak используют собственную базу данных PostgreSQL.
Адрес задаётся переменными `DB_HOST` и `DB_PORT`, строка подключения сервиса собирается
в `compose.yaml`:

```text
postgresql+asyncpg://<service>:<password>@<DB_HOST>:<DB_PORT>/<service>
```

## Dev

Контейнер `postgres:17-alpine` описан в `compose.dev.yaml`: порт `5432`, пользователь
`postgres` / `postgres`, том `postgres-data`, healthcheck `pg_isready`. Скрипт
`infra/postgres/init/01-databases.sql` выполняется при первой инициализации тома и
создаёт пользователя и БД для `admin`, `home`, `office`, `chat`, `portal`, `keycloak`.

Пароли в init-скрипте совпадают с `.env.example`:

| БД / пользователь | Пароль |
|---|---|
| `admin` | `admin` |
| `home` | `home` |
| `office` | `office` |
| `chat` | `chat` |
| `portal` | `portal` |
| `keycloak` | `keycloak` |

## Прод

Postgres внешний — контейнер с БД в `compose.yaml` отсутствует. Перед первым запуском
на внешнем сервере вручную создаются БД и пользователи `admin`, `home`, `office`,
`chat`, `portal`, `keycloak`; соответствующие пароли задаются в `.env`
(`*_DB_PASSWORD`, `KEYCLOAK_DB_PASSWORD`), а `DB_HOST` указывает на сервер БД.

Миграции применяются после запуска контейнеров: `docker compose exec <service> alembic upgrade head`
или `make migrate-all` в dev-стенде.
