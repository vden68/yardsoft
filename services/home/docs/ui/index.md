# UI

Серверный рендеринг на Jinja2 (`src/home/templating.py`), стили — Bootstrap 5.3.3
с CDN плюс собственный `static/css/app.css`.

## Шаблоны

| Файл | Назначение |
|---|---|
| `templates/base.html` | Базовый каркас: `<head>`, подключение Bootstrap и `app.css`, навбар, блоки `title`, `content`, `scripts` |
| `templates/partials/navbar.html` | Верхняя панель: название сервиса и, для авторизованного пользователя, имя и кнопка «Выйти» |
| `templates/pages/index.html` | Главная кабинета: приветствие по `user.name` и заглушка о будущем содержимом |

## Переменные шаблонов

- `title` — глобальная переменная окружения Jinja2 из `Settings.title`
  (по умолчанию «Кабинет жителя»).
- `user` — словарь текущего пользователя (`sub`, `name`, `email`, `roles`),
  передаётся в шаблон главной страницы.

## Статика

Монтируется по пути `/static` из `src/home/static`.

## Журнал изменений

[log.md](log.md)
