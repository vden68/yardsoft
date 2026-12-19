# Макет и шаблоны

## base.html

Основа всех страниц (`src/admin/templates/base.html`):

| Элемент | Что делает |
|---|---|
| `<html lang="ru">`, `<meta viewport>` | язык и масштаб для мобильных |
| `<title>` | блок `title`, по умолчанию `{{ title }}` |
| Bootstrap 5.3.3 (CSS) | с CDN jsDelivr |
| `static/css/app.css` | стили сервиса поверх Bootstrap (сейчас только комментарий-заглушка) |
| `partials/navbar.html` | навигация над содержимым |
| `<main class="container py-4">` | блок `content` — содержимое страницы |
| Bootstrap 5.3.3 (`bootstrap.bundle.min.js`) | с CDN, в конце `<body>`; блок `scripts` — скрипты страницы |

Блоки для переопределения: `title`, `content`, `scripts`.

`title` — глобальная переменная окружения Jinja2 (`templating.py`): значение `Settings.title`,
по умолчанию «Администрирование платформы». Используется в `<title>` и как текст бренда в navbar.

Bootstrap подключается с `cdn.jsdelivr.net`: в сети без выхода в интернет стили и JS не загрузятся.

## partials/navbar.html

- Бренд — ссылка на главную (`url_for('index')`) с текстом `{{ title }}`.
- Если в контексте есть `user`: имя `user.name` и кнопка «Выйти» (`btn-outline-secondary btn-sm`)
  со ссылкой на `url_for('logout')`.

`user` не является глобальной переменной — роутер передаёт его явно. Без `user` в контексте
правая часть navbar не выводится.

## Статика

Каталог `src/admin/static/` смонтирован в `create_app()` на `/static`. В шаблонах —
`url_for('static', path='css/app.css')`. Сервис-специфичные стили добавляются в `app.css`.
