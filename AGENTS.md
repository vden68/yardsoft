# Yardsoft

Платформа для коттеджных посёлков и СНТ: пять независимых сервисов на FastAPI (async SQLAlchemy, Postgres,
Jinja2 + Bootstrap из CDN), вход через Keycloak, спереди nginx. Быстрый старт и чек-лист «Новый сервис» — в `README.md`.

## Команды

Из корня репозитория:

```bash
make dev                                    # собрать и поднять postgres, keycloak, nginx, сервисы
make migrate-all                            # миграции всех сервисов
make test                                   # pytest во всех сервисах; БД не нужна
make lint                                   # ruff check + ruff format --check во всех сервисах
make revision s=admin m="create settings"   # миграция сервиса по изменениям моделей
make migrate s=admin                        # применить миграции сервиса
```

`make dev`, `make migrate*` и `make revision` требуют Docker. Для одного сервиса — из `services/<name>/`:

```bash
uv sync                                       # зависимости
uv run pytest -q                              # один тест: uv run pytest tests/test_app.py::test_health
uv run ruff check . && uv run ruff format --check .
```

## Структура

- `services/<name>/` — сервис со своей БД, зависимостями, `migrations/`, `src/<name>/`, `tests/`. Пакет называется как сервис, точка входа — `<name>.main:app`.
- Внутри пакета: `main.py` (`create_app()`), `config.py` (`Settings`), `auth.py` (Keycloak, зависимость `CurrentUser`), `db.py` (`Base`, `engine`, `get_session`), `models/`, `routers/` (модуль на группу роутеров), `templates/`, `static/`.
- `infra/nginx/templates/<name>.conf.template` — поддомен `<name>.${BASE_DOMAIN}`; `infra/keycloak/realm/` — realm с клиентами и ролями; `infra/postgres/init/` — БД для dev.

## Соглашения

- Общего Python-пакета нет: `auth.py`, `db.py`, `routers/health.py` в сервисах — копии; правку общего кода вносите во все сервисы, где он есть.
- Доступ задаёт `allowed_roles` в `config.py`: admin — `platform-admin`, home — `resident`, office — `board`, chat — `resident` и `board`; portal публичный, без Keycloak и сессии.
- Защищённый роутер принимает `user: CurrentUser`: аноним — редирект на `/login`, чужая роль — 403. В WebSocket (`chat/routers/ws.py`) проверка делается вручную.
- Настройки — только поля `Settings`; переменные окружения называются как поля, в UPPER_SNAKE. Тексты интерфейса — по-русски, комментарии в коде — по-английски.
- Стиль — `ruff.toml` в корне (строка 100, E/F/W/I/UP/B/SIM/RUF); у сервисов своего конфига нет.
- Тесты — `tests/test_*.py` с фикстурой `client` из `conftest.py`, который задаёт и переменные окружения.

## Подводные камни

- Настройки читаются при импорте: без `SECRET_KEY`, `DATABASE_URL`, `OIDC_ISSUER`, `OIDC_CLIENT_SECRET` (в portal — `DATABASE_URL`, `PUBLIC_URL`, `HOME_URL`) импорт падает с `ValidationError`. Корневой `.env` — для compose (имена вида `ADMIN_SECRET_KEY`); для запуска без Docker копируйте `services/<name>/.env.example` в `.env` того же каталога.
- Новая модель попадёт в автогенерацию миграции, только если импортирована в `models/__init__.py`.
- CI ставит зависимости через `uv sync --locked`: после правки `pyproject.toml` нужен `uv lock`.
- В dev-контейнер монтируются только `src/` и `migrations/`: новые зависимости вступают в силу после пересборки (`make dev`).
- Realm и тестовые пользователи импортируются только при первом запуске Keycloak: правки в `infra/keycloak/` не увидит уже развёрнутый dev-стенд.
- Вход через Keycloak работает только по адресам вида `http://<name>.localhost`: redirect URI клиентов в realm заданы относительно root URL. Тестовые пользователи (пароль `dev`) — в таблице `README.md`.

## Коммиты и PR

Единого формата коммитов нет (история короткая, сообщения без префиксов), шаблона PR нет. CI сервиса запускается при изменениях в `services/<name>/**` и `ruff.toml`.
