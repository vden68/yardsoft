# Страницы и статика

Роутер `src/portal/routers/pages.py`. Доступ публичный, без входа.

## GET /

Главная страница: рендерит `pages/index.html` через общий `templates` (`src/portal/templating.py`).
Параметров нет, всегда 200 HTML.

В HTML выводятся meta description, canonical, Open Graph и — при выключенной индексации —
`<meta name="robots" content="noindex, nofollow">` ([ui/layout.md](../ui/layout.md)).

## GET /static/*

Статика из `src/portal/static/`, смонтирована в `create_app()` на `/static`.
Отдаётся `StaticFiles` FastAPI; используется для `css/app.css` ([ui/layout.md](../ui/layout.md)).
