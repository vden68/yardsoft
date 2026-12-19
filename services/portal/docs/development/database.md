# База данных и миграции

## Подключение

`src/portal/db.py`: `create_async_engine(Settings.database_url, pool_pre_ping=True)`,
`SessionLocal` (`expire_on_commit=False`), зависимость `get_session()` для маршрутов,
`Base` (DeclarativeBase). Пул закрывается в `lifespan` при остановке приложения (`engine.dispose()`).

Сейчас база используется только проверкой `/ready` (`SELECT 1`). Моделей и таблиц нет,
`get_session` пока никем не подключён.

В dev БД `portal` и пользователь `portal` создаются `infra/postgres/init/01-databases.sql`.
В прод-`compose.yaml` строка подключения: `postgresql+asyncpg://portal:<PORTAL_DB_PASSWORD>@<DB_HOST>:<DB_PORT>/portal`.

## Модели

- Модули моделей — `src/portal/models/`, наследуют `Base`.
- Модель попадёт в автогенерацию миграции, только если импортирована в `src/portal/models/__init__.py`.
- Имя новой модели — по смыслу таблицы; слой данных пока не заведён, соглашения появятся с первой моделью.

## Миграции (Alembic)

`alembic.ini` в каталоге сервиса; `migrations/env.py` берёт URL из `get_settings().database_url`
(а не из `alembic.ini`) и `target_metadata = Base.metadata`. Каталог `migrations/versions/` пуст —
применять пока нечего.

Из корня репозитория (при запущенном `make dev`):

```bash
make revision s=portal m="create news"   # автогенерация по изменениям моделей
make migrate s=portal                    # alembic upgrade head в контейнере
make migrate-all                         # по всем сервисам
```

На проде после обновления образов:

```bash
docker compose exec portal alembic upgrade head
```
