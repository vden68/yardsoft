# Страницы

Шаблоны страниц — `src/office/templates/pages/`, маршруты — `src/office/routers/pages.py`.
Коды ответов — в [api/pages.md](../api/pages.md), основа шаблонов — в [layout.md](layout.md).

## Главная (`/`, `pages/index.html`)

Единственная страница сервиса. Наследует `base.html`, заполняет блок `content`:

- заголовок `h3`: «Здравствуйте, {{ user.name }}!»;
- текст-заполнитель `text-body-secondary`: «Здесь будет кабинет председателя и правления посёлка.»

`user` передаётся в контекст роутером (`{"user": user}`); `user.name` — имя из сессии
(claim `name` или `preferred_username`). Для `chairman` — «Председатель Правления».

Кабинет (участки, правление, задачи) ещё не реализован.

## Соглашения для новых страниц

Приняты в репозитории (`AGENTS.md`):

- Шаблон — `templates/pages/<страница>.html` от `base.html` с блоком `content`.
- Маршрут — в `routers/<группа>.py`, аргументы `request: Request, user: CurrentUser`,
  ответ — `templates.TemplateResponse(request, "pages/<страница>.html", {...})`.
- Пункт меню — в `partials/navbar.html`.
- Тексты интерфейса — по-русски.
- Тест на страницу — по правилам [development/testing.md](../development/testing.md).
