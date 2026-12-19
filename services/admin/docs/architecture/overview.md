# Архитектура сервиса

## Назначение

`admin` — супер-админка платформы Yardsoft: настройки всей системы. Один из пяти независимых
сервисов на FastAPI за общим nginx; вход общий для платформы — Keycloak (realm `yardsoft`).
Сервис открыт только роли `platform-admin`, на проде дополнительно действует allowlist IP в nginx
([deployment/nginx.md](../deployment/nginx.md)).

Сейчас это каркас: реализованы вход через Keycloak, проверка роли, одна страница-приветствие
и проверки здоровья. Моделей, таблиц и миграций нет ([development/database.md](../development/database.md)).

## Стек

| Слой | Библиотеки |
|---|---|
| HTTP | Python 3.12, FastAPI, Uvicorn |
| Вход | Authlib (интеграция Starlette) — OIDC-клиент Keycloak, Authorization Code Flow с PKCE |
| Сессия | `SessionMiddleware` (Starlette), подпись itsdangerous |
| БД | SQLAlchemy 2 (asyncio) + asyncpg, Alembic |
| Страницы | Jinja2, Bootstrap 5.3 (CDN) |
| Инструменты | uv (зависимости, `uv.lock`), Docker, pytest, ruff |

Зависимости — `pyproject.toml`; стиль кода — `ruff.toml` в корне репозитория.

## Структура кода

| Путь | Назначение |
|---|---|
| `src/admin/main.py` | `create_app()`: приложение, `SessionMiddleware`, `/static`, подключение роутеров, обработчик `LoginRequired` (редирект на `/login`); `lifespan` закрывает пул БД при остановке |
| `src/admin/config.py` | `Settings` (pydantic-settings) и `get_settings()` с кэшем |
| `src/admin/auth.py` | OIDC-клиент Keycloak, `current_user` / `CurrentUser`, `LoginRequired`, маршруты `/login`, `/auth/callback`, `/logout` |
| `src/admin/db.py` | `Base`, `engine`, `SessionLocal`, зависимость `get_session()` |
| `src/admin/templating.py` | `templates` (Jinja2), глобальная переменная `title` |
| `src/admin/models/__init__.py` | `Base`; сюда импортируются модели, чтобы Alembic их видел |
| `src/admin/routers/health.py` | `/health`, `/ready` |
| `src/admin/routers/pages.py` | страницы (сейчас `GET /`) |
| `src/admin/templates/` | `base.html`, `partials/navbar.html`, `pages/<страница>.html` |
| `src/admin/static/css/app.css` | стили сервиса поверх Bootstrap |
| `migrations/` | Alembic: `env.py` (URL из `DATABASE_URL`, `target_metadata = Base.metadata`), `versions/` пуст |
| `tests/` | `conftest.py` (окружение, фикстура `client`), `test_app.py` |
| `alembic.ini`, `Dockerfile`, `.env.example` | конфигурация миграций, сборка образа, пример окружения |

Общего Python-пакета у сервисов нет: `auth.py`, `db.py`, `routers/health.py` здесь — копии
одноимённых файлов других сервисов, править нужно во всех сразу (`AGENTS.md`).

## Путь запроса

1. nginx принимает запрос на `admin.<домен>`, проверяет allowlist IP и проксирует в контейнер
   `admin:8000`; uvicorn запущен с `--proxy-headers`, поэтому scheme и host берутся из `X-Forwarded-*`.
2. `SessionMiddleware` восстанавливает сессию из подписанной cookie `session`.
3. Маршрутизатор выбирает обработчик:
   - публичные `/health`, `/ready`, `/login`, `/auth/callback`, `/logout` и `/static/*`;
   - остальные принимают `user: CurrentUser`: нет пользователя в сессии — `LoginRequired` и редирект
     307 на `/login`; нет роли из `allowed_roles` — 403.
4. Страница рендерится Jinja2 в HTML; проверки здоровья отвечают JSON.

## Маршруты

| Метод | Путь | Доступ | Результат | Подробности |
|---|---|---|---|---|
| GET | `/health` | публичный | 200 JSON | [api/health.md](../api/health.md) |
| GET | `/ready` | публичный | 200 / 503 JSON | [api/health.md](../api/health.md) |
| GET | `/login` | публичный | 302 → Keycloak | [api/auth.md](../api/auth.md) |
| GET | `/auth/callback` | обратный вызов Keycloak | 307 → `/` | [api/auth.md](../api/auth.md) |
| GET | `/logout` | публичный | 302 → Keycloak end session | [api/auth.md](../api/auth.md) |
| GET | `/` | `platform-admin` | 200 HTML / 307 / 403 | [api/pages.md](../api/pages.md), [ui/pages.md](../ui/pages.md) |
| GET | `/static/*` | публичный | файлы из `static/` | [ui/layout.md](../ui/layout.md) |

## Смежные файлы репозитория

| Что | Где |
|---|---|
| Realm, клиент `admin`, роль `platform-admin` | `infra/keycloak/realm/yardsoft-realm.json` |
| Тестовые пользователи (dev) | `infra/keycloak/dev/yardsoft-users-0.json` |
| Сервис в compose, переменные | `compose.yaml`, `compose.dev.yaml` |
| Виртуальный сервер и allowlist | `infra/nginx/templates/admin.conf.template`, `infra/nginx/admin-access.dev.conf` |
| БД и пользователь для dev | `infra/postgres/init/01-databases.sql` |
| CI | `.github/workflows/admin.yml`, `.github/workflows/service.yml` |
| Команды | `Makefile` (корень) |
