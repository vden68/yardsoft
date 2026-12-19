# admin — супер-админка платформы

Настройки всей системы. Доступ: роль `platform-admin` (только разработчики/владельцы).
Адрес: `http://admin.localhost` (dev). На проде дополнительно закрыт allowlist'ом IP в nginx.

```bash
uv sync                 # зависимости
uv run pytest           # тесты
uv run ruff check .     # линтер
```

Миграции (из корня репозитория, при запущенном `make dev`):

```bash
make revision s=admin m="create settings"
make migrate s=admin
```

## Документация

Оглавление — [docs/index.md](docs/index.md): архитектура и вход через Keycloak, маршруты (API),
страницы и шаблоны, запуск и настройка, база и миграции, тесты, Docker, nginx и CI.
Журнал изменений документации — [docs/log.md](docs/log.md).
