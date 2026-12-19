# Тесты

Каталог `tests/`, pytest (`testpaths = ["tests"]` в `pyproject.toml`). База и Keycloak не нужны:
запросы идут через `fastapi.testclient.TestClient`, а метаданные Keycloak запрашиваются только
при входе, поэтому импорт приложения без Keycloak проходит.

## Окружение (`conftest.py`)

- До импорта `office.main` переменные `SECRET_KEY`, `DATABASE_URL`, `OIDC_ISSUER`, `OIDC_CLIENT_SECRET`
  задаются через `os.environ.setdefault`: настройки читаются при импорте, без них — `ValidationError`.
- Фикстура `client` — `TestClient(app, follow_redirects=False)`: редиректы проверяются по коду
  ответа и заголовку `location`.

## Что покрыто (`test_app.py`)

| Тест | Проверяет |
|---|---|
| `test_health` | `GET /health` → 200, `{"status": "ok"}` |
| `test_index_redirects_anonymous_to_login` | `GET /` анонимом → 307, `location` заканчивается на `/login` |

Не покрыто: `/ready` (нужна база), `/login`, `/auth/callback`, `/logout` (нужен Keycloak),
страница для вошедшего пользователя. Поведение входа проверяется вручную на dev-стенде по
тестовым пользователям ([architecture/auth.md](../architecture/auth.md)).

## Соглашения

- Имена: `tests/test_<объект>.py`, тест — `test_<поведение>` (`AGENTS.md`).
- Вошедший пользователь в тесте — подмена зависимости `current_user` из `src/office/auth.py`
  через `app.dependency_overrides`; сессия БД — подмена `get_session` из `src/office/db.py` тем же способом.
  Для этого роутер должен использовать `get_session` напрямую, без обёрток.
- `app` в `src/office/main.py` — синглтон модуля: подмены снимаются после каждого теста
  (`app.dependency_overrides.clear()` в фикстуре), иначе тест анонима, идущий после теста
  вошедшего, получит 200 вместо 307.
- Новые пакеты в `pyproject.toml` ради тестов не добавляются.

## Запуск

В каталоге `services/office`:

```bash
uv run pytest -q                              # все тесты
uv run pytest tests/test_app.py::test_health  # один тест
```

По всем сервисам — `make test` из корня репозитория. Линтер — `uv run ruff check .` и
`uv run ruff format --check .` (правила — `ruff.toml` корня: строка 100, Python 3.12, наборы
E/F/W/I/UP/B/SIM/RUF). Порога покрытия нет.

## CI

Те же команды выполняются в GitHub Actions при изменении `services/office/**` —
[deployment/ci.md](../deployment/ci.md).
