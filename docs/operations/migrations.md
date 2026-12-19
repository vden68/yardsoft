# Миграции

Миграции ведутся Alembic в каждом сервисе отдельно (`services/<name>/migrations/`),
конфигурация — `alembic.ini`, подключение к БД — `migrations/env.py`.

## Команды

Из корня репозитория при запущенном `make dev`:

```bash
make revision s=admin m="create settings"   # автогенерация миграции по моделям
make migrate s=admin                        # применить миграции сервиса
make migrate-all                            # применить миграции всех сервисов
```

Напрямую в контейнере: `docker compose -f compose.yaml -f compose.dev.yaml exec <service> alembic upgrade head`.

## Правила

- Автогенерация видит только модели, импортированные в `models/__init__.py`.
- Новая миграция создаётся после изменения моделей; файл миграции коммитится вместе
  с кодом.
- На проде миграции применяются после `docker compose up -d`:
  `docker compose exec <service> alembic upgrade head` для каждого сервиса.
- Сейчас большинство сервисов — каркасы без таблиц; миграции появляются вместе с
  первыми моделями.
