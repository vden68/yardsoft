# Тесты

Набор — `tests/`, запуск из `services/portal`: `uv run pytest` (по всем сервисам — `make test`).
Порогов покрытия нет.

## Окружение — `tests/conftest.py`

Настройки читаются при импорте приложения, поэтому `conftest.py` до импорта выставляет
`DATABASE_URL`, `PUBLIC_URL`, `HOME_URL` через `os.environ.setdefault`. База и Keycloak тестам
не нужны: `/ready` в тестах не вызывается, а `TestClient` поднимает приложение без обращений к БД.

Фикстура `client` импортирует `portal.main.app` и отдаёт `TestClient(app, follow_redirects=False)`
в контекстном менеджере (срабатывает `lifespan`).

## Покрытие — `tests/test_app.py`

| Тест | Что проверяет |
|---|---|
| `test_health` | `GET /health` → 200 `{"status": "ok"}` |
| `test_index_is_public_and_not_indexed_by_default` | `GET /` → 200, `noindex, nofollow` и canonical на `http://portal.localhost/` |
| `test_robots_disallows_everything_when_indexing_is_off` | `/robots.txt` при выключенной индексации: `Disallow: /` |
| `test_robots_points_to_sitemap_when_indexing_is_on` | с `monkeypatch` на `get_settings().allow_indexing = True` — `Allow: /` и `Sitemap:` |
| `test_sitemap_lists_public_pages` | `/sitemap.xml` → `application/xml` и `<loc>` главной |

## Соглашения

- Имена: файл `tests/test_<объект>.py`, тест `test_<поведение>`.
- Индексация в тестах переключается через `monkeypatch.setattr(get_settings(), "allow_indexing", True)` —
  кэшированный экземпляр `Settings` один на процесс.
- При добавлении публичной страницы — тест на её маршрут и на присутствие в `SITEMAP_PATHS`.
