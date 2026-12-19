# chat — чат посёлка

Доступ: роли `resident` и `board`. Адрес: `http://chat.localhost` (dev). Сообщения идут по WebSocket `/ws`.

Рассылка сообщений (`src/chat/hub.py`) пока живёт в памяти процесса — это работает только
с одной репликой сервиса. Для нескольких реплик (Kubernetes) замените `Hub` на реализацию
через Redis pub/sub, интерфейс `connect / disconnect / broadcast` останется тем же.

```bash
uv sync                 # зависимости
uv run pytest           # тесты
uv run ruff check .     # линтер
```

Миграции (из корня репозитория, при запущенном `make dev`):

```bash
make revision s=chat m="create messages"
make migrate s=chat
```
