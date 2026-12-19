# База данных и миграции

## Подключение

`src/office/db.py`:

- `engine` — `create_async_engine(database_url, pool_pre_ping=True)`, драйвер asyncpg;
- `SessionLocal` — `async_sessionmaker(engine, expire_on_commit=False)`;
- `get_session()` — зависимость FastAPI для роутеров, отдаёт `AsyncSession` и закрывает его после запроса;
- `Base` — базовый класс моделей (`DeclarativeBase`).

Пул соединений закрывается в `lifespan` при остановке приложения. URL берётся из `DATABASE_URL`
([configuration.md](configuration.md)). База и пользователь сервиса называются `office`: в dev их создаёт
`infra/postgres/init/01-databases.sql`, на проде — вручную на внешнем Postgres.

Пока `get_session()` нигде не используется: ни одной таблицы нет.

## Состояние схемы

Таблиц нет. `src/office/models/__init__.py` содержит только `Base`, в `migrations/versions/` нет файлов.

## Модели

- Модель — класс `Base` в `src/office/models/<имя>.py`.
- Модель попадёт в автогенерацию миграции, только если импортирована в `models/__init__.py`.

## Миграции

Настройка: `alembic.ini` (`script_location = migrations`, имя файла `ГГГГММДД_<rev>_<slug>`),
`migrations/env.py` (URL из `DATABASE_URL`, `target_metadata = Base.metadata`, асинхронный движок).

Команды — из корня репозитория при запущенном `make dev`:

```bash
make revision s=office m="create meetings"   # сгенерировать миграцию по моделям
make migrate s=office                        # применить: alembic upgrade head
make migrate-all                             # применить миграции всех сервисов
```

Каталог `migrations/` смонтирован в контейнер, поэтому сгенерированный файл сразу появляется
в `services/office/migrations/versions/`. Перед применением файл нужно просмотреть: автогенерация
не отслеживает некоторые изменения (например, `check`-ограничения у существующих таблиц) —
такие правки вносятся в миграцию вручную.

В образ копируются `alembic.ini` и `migrations/`, на проде миграции применяются командой
`docker compose exec office alembic upgrade head`.
