# Маршруты страниц

Роутер `src/admin/routers/pages.py`. Каждая страница принимает `user: CurrentUser`
([architecture/auth.md](../architecture/auth.md)). Что отображается — в [ui/pages.md](../ui/pages.md).

## GET /

Главная страница.

| Кто запрашивает | Ответ |
|---|---|
| Аноним (нет `user` в сессии) | 307 на `/login` |
| Вошедший без роли `platform-admin` | 403, JSON `{"detail": "Недостаточно прав"}` |
| Роль `platform-admin` | 200, HTML из `pages/index.html` |

Редирект анонима проверяется тестом `test_index_redirects_anonymous_to_login`
([development/testing.md](../development/testing.md)).

## GET /static/{path}

Статика из `src/admin/static/`, подключена в `create_app()` через `StaticFiles`. Публичная,
без авторизации. Сейчас — только `css/app.css` ([ui/layout.md](../ui/layout.md)).
