# HTTP-эндпоинты

Все эндпоинты обслуживаются приложением `chat.main:app`.

| Метод | Путь | Авторизация | Ответ |
|---|---|---|---|
| GET | `/health` | нет | `200 {"status": "ok"}` |
| GET | `/ready` | нет | `200 {"status": "ok"}`, либо `503 {"status": "db unavailable"}` |
| GET | `/` | роль `resident` или `board` | HTML страницы чата |
| GET | `/login` | нет | `307` редирект на Keycloak |
| GET | `/auth/callback` | нет | `307` редирект на `/` после сохранения сессии |
| GET | `/logout` | нет | `307` редирект на `end_session_endpoint` Keycloak |
| — | `/static/*` | нет | Статические файлы `src/chat/static` |

## Особенности

- `/health` не обращается к внешним зависимостям и используется в `HEALTHCHECK` Dockerfile.
- `/ready` выполняет `SELECT 1` через `chat.db.engine`; при любой ошибке SQLAlchemy
  или ОС возвращает `503`.
- Анонимный запрос к `/` перенаправляется на `/login` (`LoginRequired` →
  `RedirectResponse`, код `307`).
- Пользователь с ролью вне `allowed_roles` получает
  `403 {"detail": "Недостаточно прав"}`.
- `/logout` очищает сессию и, если есть `id_token`, передаёт его как `id_token_hint`
  в `post_logout_redirect_uri = /`.
- Интерактивная документация Swagger/OpenAPI не подключена.

## Документация

- [index.md](index.md) — индекс раздела.
- [log.md](log.md) — журнал изменений.
- [websocket.md](websocket.md) — WebSocket-эндпоинт.
