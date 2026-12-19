# Yardsoft

Платформа для коттеджных посёлков и СНТ: пять независимых сервисов на FastAPI за nginx, вход через Keycloak.
Быстрый старт и чек-лист «Новый сервис» — в `README.md`.

## Структура проекта

- `services/<name>/` — сервис со своей БД и зависимостями: `pyproject.toml`, `uv.lock`, `migrations/`, `src/<name>/`, `tests/`. Точка входа — `<name>.main:app`.
- Внутри пакета: `main.py`, `config.py`, `auth.py`, `db.py`, `models/`, `routers/`, `templates/`, `static/`.
- `infra/` — nginx (поддомен на сервис), realm Keycloak, init-скрипты Postgres.

## Команды сборки, тестирования и запуска

Из корня репозитория:

```bash
make dev                                    # postgres, keycloak, nginx, сервисы; собирает образы
make migrate-all                            # миграции всех сервисов
make revision s=admin m="create settings"   # миграция по изменениям моделей
make migrate s=admin                        # применить миграции сервиса
make test                                   # pytest во всех сервисах; БД не нужна
make lint                                   # ruff check и ruff format --check во всех сервисах
```

Внутри `services/<name>/`:

```bash
uv run pytest -q                            # один тест: uv run pytest tests/test_app.py::test_health
uv run ruff check . && uv run ruff format --check .
uv run uvicorn admin.main:app --reload      # без Docker; нужен .env из .env.example
```

## Стиль кода, именование и тесты

- Стиль — `ruff.toml` в корне: строка 100, отступ 4 пробела, правила E/F/W/I/UP/B/SIM/RUF.
- Общего Python-пакета нет: `auth.py`, `db.py`, `routers/health.py` в сервисах — копии; правьте во всех сервисах сразу.
- Имена: `routers/<группа>.py`, `templates/pages/<страница>.html`, `tests/test_<объект>.py` и `test_<поведение>`; переменные окружения — поля `Settings` в UPPER_SNAKE.
- Роли (`allowed_roles` в `config.py`): admin — `platform-admin`, home — `resident`, office — `board`, chat — `resident` и `board`; portal публичный, без Keycloak. Защищённый роутер принимает `user: CurrentUser`: аноним — редирект на `/login`, чужая роль — 403; в WebSocket (`chat/routers/ws.py`) проверка повторяется вручную.
- Тексты интерфейса — по-русски, комментарии в коде — по-английски.
- Тесты — через `TestClient`, без БД и Keycloak; порогов покрытия нет.

## Подводные камни

- Настройки читаются при импорте: без `SECRET_KEY`, `DATABASE_URL`, `OIDC_*` — `ValidationError`. Набор — в `services/<name>/.env.example`; корневой `.env` — только для compose.
- Модель попадёт в автогенерацию миграции, только если импортирована в `models/__init__.py`.
- В dev-контейнеры монтируются только `src/` и `migrations/`: после правки `pyproject.toml` нужны `make lock` и `make dev`.
- Realm и dev-пользователи импортируются только при первом запуске Keycloak: правки в `infra/keycloak/` не увидит существующий стенд.
- Вход через Keycloak работает только через поддомен сервиса (`<name>.<домен>`): redirect URI клиентов в realm относительные. Тестовые пользователи (пароль `dev`) — в `README.md`.

## Коммиты и пулл реквесты

Формат коммитов не сложился (пять коротких сообщений без префиксов), шаблона и требований к PR нет.
