# База данных и миграции

## Подключение

`src/home/db.py`:

- `engine = create_async_engine(DATABASE_URL, pool_pre_ping=True)` — асинхронный
  движок (asyncpg).
- `SessionLocal = async_sessionmaker(engine, expire_on_commit=False)`.
- `Base` — декларативная база ORM.
- `get_session()` — генератор зависимости сессии для FastAPI.
- Движок закрывается в `lifespan` приложения.

## Модели

ORM-модели размещаются в `src/home/models/`. Модули с моделями нужно
импортировать в `src/home/models/__init__.py`, чтобы Alembic autogenerate видел
их таблицы. Сейчас моделей нет.

## Миграции

- Конфигурация: `alembic.ini` (`script_location = migrations`, шаблон имени
  файла `YYYYMMDD_<rev>_<slug>`).
- `migrations/env.py` берёт `DATABASE_URL` из настроек и запускает миграции в
  асинхронном режиме; `target_metadata = Base.metadata`.
- Команды (из корня репозитория, при запущенном `make dev`):

```bash
make revision s=home m="create plots"
make migrate s=home
```

## Журнал изменений

[log.md](log.md)
