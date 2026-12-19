# Макет и шаблоны

## base.html

Основа всех страниц (`src/portal/templates/base.html`):

| Элемент | Что делает |
|---|---|
| `<html lang="ru">`, `<meta viewport>` | язык и масштаб для мобильных |
| `<title>` | блок `title`, по умолчанию `{{ title }}` |
| `<meta name="description">` | блок `description`, по умолчанию `{{ description }}` |
| `<meta name="robots">` | `noindex, nofollow` — только когда `allow_indexing` выключен |
| `<link rel="canonical">` | `{{ public_url }}{{ request.url.path }}` |
| Open Graph | `og:type=website`, `og:title` и `og:description` — из блоков `title`/`description`, `og:url` — canonical |
| Bootstrap 5.3.3 (CSS) | с CDN jsDelivr |
| `static/css/app.css` | стили сервиса поверх Bootstrap (сейчас только комментарий-заглушка) |
| `partials/navbar.html` | навигация над содержимым |
| `<main>` | блок `content` — содержимое страницы |
| `partials/footer.html` | подвал под содержимым |
| Bootstrap 5.3.3 (`bundle.min.js`) | с CDN, в конце `<body>`; блок `scripts` — скрипты страницы |

Блоки для переопределения: `title`, `description`, `content`, `scripts`.

Jinja2-глобалы задаются в `src/portal/templating.py`: `title`, `description`, `public_url`
(без завершающего `/`), `home_url`, `allow_indexing` — из `Settings`. Из `Settings` берутся
значения по умолчанию для title и description.

Bootstrap подключается с `cdn.jsdelivr.net`: в сети без выхода в интернет стили и JS не загрузятся.

## partials/navbar.html

- Бренд — ссылка на главную (`url_for('index')`) с текстом `{{ title }}`.
- Кнопка «Войти» (`btn-outline-primary btn-sm`) — ссылка на `{{ home_url }}`, кабинет жителя.
  Входа на самом портале нет: Keycloak и сессии не используются.

## partials/footer.html

Подвал (`border-top py-4 mt-5`) с текстом `{{ title }}` в контейнере.

## Статика

Каталог `src/portal/static/` смонтирован в `create_app()` на `/static`. В шаблонах —
`url_for('static', path='css/app.css')`. Сервис-специфичные стили добавляются в `app.css`.
