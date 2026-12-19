# home — кабинет жителя / садовода

Доступ: роль `resident`. Адрес: `http://home.localhost` (dev).

```bash
uv sync                 # зависимости
uv run pytest           # тесты
uv run ruff check .     # линтер
```

Миграции (из корня репозитория, при запущенном `make dev`):

```bash
make revision s=home m="create plots"
make migrate s=home
```
