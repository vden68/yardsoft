# Архитектура сервиса

## Назначение

`portal` — публичный сайт-витрина посёлка: новости, инфраструктура, участки в продаже.
Один из пяти независимых сервисов на FastAPI за общим nginx. В отличие от остальных сервисов,
`portal` открыт без входа и Keycloak не использует: кнопка «Войти» в шапке ведёт на `HOME_URL`
(кабинет жителя).

Сейчас это каркас: главная страница, SEO-маршруты и проверки здоровья. Моделей, таблиц и миграций
нет ([development/database.md](../development/database.md)).

## Стек

| Слой | Библиотеки |
|---|---|
| HTTP | Python 3.12, FastAPI, Uvicorn |
| БД | SQLAlchemy 2 (asyncio) + asyncpg, Alembic |
| Страницы | Jinja2, Bootstrap 5.3 (CDN) |
| Инструменты | uv (зависимости, `uv.lock`), Docker, pytest, ruff |

Входа и сессий нет: `SessionMiddleware` и Authlib не подключены, зависимостей для них нет.

Зависимости — `pyproject.toml`; стиль кода — `ruff.toml` в корне репозитория.

## Структура кода

| Путь | Назначение |
|---|---|
| `src/portal/main.py` | `create_app()`: приложение, `/static`, подключение роутеров; `lifespan` закрывает пул БД при остановке |
| `src/portal/config.py` | `Settings` (pydantic-settings) и `get_settings()` с кэшем |
| `src/portal/db.py` | `Base`, `engine`, `SessionLocal`, зависимость `get_session()` |
| `src/portal/templating.py` | `templates` (Jinja2), глобальные переменные для шаблонов |
| `src/portal/models/__init__.py` | `Base`; сюда импортируются модели, чтобы Alembic их видел |
| `src/portal/routers/health.py` | `/health`, `/ready` |
| `src/portal/routers/seo.py` | `/robots.txt`, `/sitemap.xml`, список `SITEMAP_PATHS` |
| `src/portal/routers/pages.py` | страницы (сейчас `GET /`) |
| `src/portal/templates/` | `base.html`, `partials/navbar.html`, `partials/footer.html`, `pages/<страница>.html` |
| `src/portal/static/css/app.css` | стили сервиса поверх Bootstrap |
| `migrations/` | Alembic: `env.py` (URL из `DATABASE_URL`, `target_metadata = Base.metadata`), `versions/` пуст |
| `tests/` | `conftest.py` (окружение, фикстура `client`), `test_app.py` |
| `alembic.ini`, `Dockerfile`, `.env.example` | конфигурация миграций, сборка образа, пример окружения |

Общего Python-пакета у сервисов нет: `db.py`, `routers/health.py` здесь — копии одноимённых файлов
других сервисов, править нужно во всех сразу (`AGENTS.md`).

## Путь запроса

1. nginx принимает запрос на `portal.<домен>` и проксирует в контейнер `portal:8000`; uvicorn
   запущен с `--proxy-headers`, поэтому scheme и host берутся из `X-Forwarded-*`. Запросы на голый
   домен и `www.` nginx перенаправляет 301 на `portal.<домен>`.
2. Проверки входа нет — любой маршрут доступен анонимно.
3. Маршрутизатор выбирает обработчик: `/health`, `/ready`, `/robots.txt`, `/sitemap.xml`,
   `/` и `/static/*`.
4. Страницы рендерятся Jinja2 в HTML; проверки здоровья отвечают JSON, SEO-маршруты — текст и XML.

## Маршруты

| Метод | Путь | Результат | Подробности |
|---|---|---|---|
| GET | `/health` | 200 JSON | [api/health.md](../api/health.md) |
| GET | `/ready` | 200 / 503 JSON | [api/health.md](../api/health.md) |
| GET | `/robots.txt` | 200 text/plain | [api/seo.md](../api/seo.md) |
| GET | `/sitemap.xml` | 200 application/xml | [api/seo.md](../api/seo.md) |
| GET | `/` | 200 HTML | [api/pages.md](../api/pages.md), [ui/pages.md](../ui/pages.md) |
| GET | `/static/*` | файлы из `static/` | [ui/layout.md](../ui/layout.md) |

Документация FastAPI (`/docs`, `/redoc`) отключена: `docs_url=None`, `redoc_url=None`.

## Смежные файлы репозитория

| Что | Где |
|---|---|
| Сервис в compose, переменные | `compose.yaml`, `compose.dev.yaml` |
| Виртуальный сервер и редирект с голого домена | `infra/nginx/templates/portal.conf.template` |
| БД и пользователь для dev | `infra/postgres/init/01-databases.sql` |
| CI | `.github/workflows/portal.yml`, `.github/workflows/service.yml` |
| Команды | `Makefile` (корень) |
