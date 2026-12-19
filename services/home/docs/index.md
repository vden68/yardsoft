# Документация сервиса `home`

`home` — кабинет жителя / садовода (роль `resident`). Веб-сервис на FastAPI:
OIDC-аутентификация через Keycloak, серверный рендеринг Jinja2 + Bootstrap,
PostgreSQL через SQLAlchemy (async) и Alembic.

## Разделы

| Раздел | Описание | Документация |
|---|---|---|
| Архитектура | Обзор приложения, модулей и потока запроса | [architecture/index.md](architecture/index.md) |
| API | HTTP-маршруты: health/ready, login/logout, callback, главная | [api/index.md](api/index.md) |
| UI | Шаблоны Jinja2, статика, страницы | [ui/index.md](ui/index.md) |
| Аутентификация | OIDC/Keycloak, сессии, роли и доступ | [auth/index.md](auth/index.md) |
| БД и миграции | Модели, подключение к PostgreSQL, Alembic | [db/index.md](db/index.md) |
| Развёртывание | Конфигурация, Docker, запуск и тесты | [deploy/index.md](deploy/index.md) |

## Журнал изменений документации

Общий журнал: [log.md](log.md). В каждой поддиректории есть собственный
`index.md` и `log.md` с локальной историей изменений.
