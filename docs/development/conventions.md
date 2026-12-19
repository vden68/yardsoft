# Соглашения

## Стиль кода

- `ruff.toml` в корне: длина строки 100, отступ 4 пробела, правила E/F/W/I/UP/B/SIM/RUF.
- Зависимости и виртуальное окружение — `uv`, отдельно в каждом сервисе
  (`pyproject.toml`, `uv.lock`).
- Общего Python-пакета нет: `auth.py`, `db.py`, `routers/health.py` в сервисах —
  копии; при правке меняются во всех сервисах сразу.
- Комментарии в коде — по-английски, тексты интерфейса — по-русски.

## Структура сервиса

```text
services/<name>/
  Dockerfile, pyproject.toml, uv.lock, alembic.ini, .env.example
  migrations/
  src/<name>/main.py, config.py, auth.py, db.py, models/, routers/, templates/, static/
  tests/
```

Точка входа — `<name>.main:app`. Модель попадает в автогенерацию миграции только
после импорта в `models/__init__.py`.

## Именование

- Роутеры: `routers/<группа>.py`.
- Шаблоны страниц: `templates/pages/<страница>.html`.
- Тесты: `tests/test_<объект>.py`, функции `test_<поведение>`.
- Переменные окружения — поля `Settings` в `UPPER_SNAKE`.
- Документация сервиса — `services/<name>/docs/` с разделами и `log.md`.

## Доступ и роли

Роли задаются `allowed_roles` в `config.py`:

| Сервис | Разрешённые роли |
|---|---|
| `admin` | `platform-admin` |
| `home` | `resident` |
| `office` | `board` |
| `chat` | `resident`, `board` |
| `portal` | публичный, без Keycloak |

Защищённый роутер принимает `user: CurrentUser`: аноним получает редирект на `/login`,
чужая роль — 403. В WebSocket (`chat/routers/ws.py`) проверка повторяется вручную.

## Тесты и документация

- Тесты — через `TestClient`, без БД и Keycloak; порогов покрытия нет.
- Изменилось поведение — в том же коммите обновляется документация сервиса или
  платформы и добавляется строка в соответствующий `log.md`.
