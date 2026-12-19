# Обзор платформы

Yardsoft — платформа для коттеджных посёлков и СНТ. Состоит из пяти независимых
веб-сервисов, объединённых общим входом через Keycloak и общим nginx. У каждого сервиса
своя база данных в PostgreSQL, свои зависимости (`pyproject.toml`, `uv.lock`), миграции
Alembic и Docker-образ.

## Сервисы

| Сервис | Назначение | Роль Keycloak | Dev-адрес |
|---|---|---|---|
| `admin` | супер-админка платформы | `platform-admin` | http://admin.localhost |
| `home` | кабинет жителя / садовода | `resident` | http://home.localhost |
| `office` | кабинет правления КП/СНТ | `board` | http://office.localhost |
| `chat` | чат посёлка (WebSocket) | `resident`, `board` | http://chat.localhost |
| `portal` | публичный сайт-витрина (SEO) | без входа | http://portal.localhost |
| Keycloak | вход (SSO) | — | http://auth.localhost |

Подробности по каждому сервису — в разделе [services](../services/index.md)
и в `services/<name>/docs/`.

## Стек

- Python, FastAPI, Jinja2, Bootstrap, серверный рендеринг страниц.
- PostgreSQL, SQLAlchemy (async), Alembic.
- Аутентификация: OpenID Connect через Keycloak (Authorization Code + PKCE).
- Упаковка и запуск: Docker, Docker Compose, nginx как reverse proxy.
- Зависимости и окружение: `uv` в каждом сервисе отдельно.
- CI: GitHub Actions, образы публикуются в GHCR.

## Структура монорепозитория

```text
compose.yaml         базовая конфигурация (прод): сервисы, keycloak, nginx; Postgres внешний
compose.dev.yaml     dev-надстройка: postgres, bind mount, --reload, тестовые пользователи
services/<name>/     независимый сервис: Dockerfile, pyproject.toml, uv.lock, migrations/, src/, tests/
infra/nginx/         шаблоны виртуальных серверов и сниппет proxy.conf
infra/keycloak/      realm yardsoft (клиенты, роли) и dev/ — тестовые пользователи
infra/postgres/init/ создание БД и пользователей для dev
.github/workflows/   CI на сервис (lint, test, образ в GHCR) + проверка compose/nginx
docs/                документация платформы (этот каталог)
tasks/               задачи на разработку и журнал задач
```

Внутри пакета сервиса (`services/<name>/src/<name>/`): `main.py`, `config.py`, `auth.py`,
`db.py`, `models/`, `routers/`, `templates/`, `static/`.

## Границы и зависимости

- Общего Python-пакета нет: `auth.py`, `db.py`, `routers/health.py` в сервисах —
  копии, при изменениях правятся во всех сервисах сразу.
- Сервисы не обращаются друг к другу напрямую по HTTP; общие точки — Postgres
  (у каждого своя БД) и Keycloak.
- Публичный `portal` не использует Keycloak и ведёт на кабинет жителя по `HOME_URL`.
- Все внешние запросы проходят через nginx, который выбирает сервис по поддомену.

## Роли

| Роль Keycloak | Доступ |
|---|---|
| `platform-admin` | `admin` |
| `board` | `office`, `chat` |
| `resident` | `home`, `chat` |
| без роли | `portal` (публичный) |

Защищённый роутер принимает `user: CurrentUser`: аноним перенаправляется на `/login`,
чужая роль получает 403. В WebSocket `chat` проверка выполняется вручную.
