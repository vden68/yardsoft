# office — кабинет правления / администрации КП и СНТ

Работа председателя и правления посёлка. Доступ: роль `board`. Адрес: `http://office.localhost` (dev).

```bash
uv sync                 # зависимости
uv run pytest           # тесты
uv run ruff check .     # линтер
```

Миграции (из корня репозитория, при запущенном `make dev`):

```bash
make revision s=office m="create meetings"
make migrate s=office
```

## Документация

Оглавление — [docs/index.md](docs/index.md): архитектура и вход через Keycloak, маршруты (API),
страницы и шаблоны, запуск и настройка, база и миграции, тесты, Docker, nginx и CI.
Журнал изменений документации — [docs/log.md](docs/log.md).
