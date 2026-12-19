# Архитектура

## Назначение

`home` — веб-кабинет жителя / садовода. Доступ предоставляется пользователям
с ролью `resident`. Адрес в dev-окружении: `http://home.localhost`.

## Стек

- Python >= 3.12, FastAPI, Uvicorn
- Jinja2 (серверный рендеринг), Bootstrap 5.3.3 с CDN
- Authlib (OIDC-клиент Keycloak)
- Starlette `SessionMiddleware` (cookie-сессии)
- SQLAlchemy 2 (async) + asyncpg, Alembic
- Pydantic Settings
- Тесты: pytest + `fastapi.testclient`; линтер: ruff

## Структура кода

```
src/home/
  main.py        — фабрика приложения, middleware, роутеры, обработчик LoginRequired
  config.py      — настройки Settings (Pydantic Settings, .env)
  auth.py        — OIDC-клиент, /login, /auth/callback, /logout, CurrentUser
  db.py          — Base, async-engine, SessionLocal, get_session
  templating.py  — окружение Jinja2, глобальная переменная title
  models/        — ORM-модели (импорт для Alembic autogenerate)
  routers/       — health.py (/health, /ready), pages.py (/)
  templates/     — base.html, partials/navbar.html, pages/index.html
  static/css/    — app.css
migrations/      — Alembic env.py и версии миграций
tests/           — conftest.py, test_app.py
```

## Поток запроса

1. `main.create_app()` собирает `FastAPI`, подключает `SessionMiddleware`,
   монтирует `/static` и включает роутеры `health`, `auth`, `pages`.
2. Защищённые страницы объявляют зависимость `CurrentUser`. Она читает
   пользователя из сессии; при отсутствии — бросает `LoginRequired`, который
   приложение превращает в редирект на `/login`; при нехватке ролей — 403.
3. Жизненный цикл (`lifespan`) закрывает движок БД при остановке приложения.

## Документация

- [API](../api/index.md)
- [UI](../ui/index.md)
- [Аутентификация](../auth/index.md)
- [БД и миграции](../db/index.md)
- [Развёртывание](../deploy/index.md)
