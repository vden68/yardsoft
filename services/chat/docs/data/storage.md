# База данных и миграции

## Подключение

`src/chat/db.py`:

- `engine = create_async_engine(DATABASE_URL, pool_pre_ping=True)` —
  асинхронный драйвер `asyncpg`;
- `Base` — декларативная база SQLAlchemy;
- `SessionLocal` — `async_sessionmaker(..., expire_on_commit=False)`;
- `get_session()` — зависимость FastAPI, выдающая `AsyncSession` на запрос.

При завершении работы приложения (`lifespan` в `main.py`) вызывается
`engine.dispose()`.

Сейчас в БД приложение обращается только в `/ready` (`SELECT 1`); таблиц и ORM-моделей
ещё нет.

## Модели

`src/chat/models/__init__.py` экспортирует `Base`. Комментарий в модуле требует
импортировать каждую модель в `models/__init__.py`, чтобы автогенерация Alembic
видела её таблицы.

## Alembic

- Конфигурация: `alembic.ini` (`script_location = migrations`,
  `prepend_sys_path = .`, шаблон имени файла
  `%(year)d%(month).2d%(day).2d_%(rev)s_%(slug)s`).
- URL БД берётся не из `alembic.ini`, а из `chat.config.get_settings().database_url`.
- `migrations/env.py` поддерживает offline- и online-режимы; online использует
  асинхронный движок и `connection.run_sync(do_run_migrations)`.
- Версии миграций: `migrations/versions/` (пока пусто).

Команды (выполняются из корня всего репозитория при запущенном `make dev`):

```bash
make revision s=chat m="create messages"
make migrate s=chat
```

## Документация

- [index.md](index.md) — индекс раздела.
- [log.md](log.md) — журнал изменений.
