# Настройки

`Settings` — `src/portal/config.py` (pydantic-settings), поля читаются из переменных окружения
в UPPER_SNAKE-регистре и из файла `.env` в каталоге сервиса (`extra="ignore"`).
`get_settings()` кэширует экземпляр, поэтому настройки читаются один раз при импорте приложения:
без обязательных переменных импорт падает с `ValidationError`.

| Поле | Переменная | Обязательное | По умолчанию | Назначение |
|---|---|---|---|---|
| `title` | `TITLE` | нет | `Посёлок` | название в `<title>` и шапке |
| `description` | `DESCRIPTION` | нет | `Официальный сайт посёлка: новости, инфраструктура, участки в продаже.` | meta description и `og:description` |
| `database_url` | `DATABASE_URL` | да | — | строка подключения SQLAlchemy, драйвер asyncpg |
| `public_url` | `PUBLIC_URL` | да | — | канонический адрес сайта для canonical и `sitemap.xml` |
| `home_url` | `HOME_URL` | да | — | адрес кабинета жителя для кнопки «Войти» |
| `allow_indexing` | `ALLOW_INDEXING` | нет | `false` | включает индексацию: `robots.txt` с `Allow` и отсутствие `noindex` |

`PUBLIC_URL` в шаблонах и SEO-маршрутах используется без завершающего `/`
(`public_url.rstrip("/")`).

## Где задаются значения

| Окружение | Источник |
|---|---|
| Локально без Docker | `services/portal/.env` (пример — `.env.example`) |
| Dev (`make dev`) | корневой `.env` + `compose.yaml` / `compose.dev.yaml` |
| Прод | корневой `.env`: `BASE_DOMAIN`, `PUBLIC_SCHEME`, `PORTAL_DB_PASSWORD`, `PORTAL_ALLOW_INDEXING` |
| Тесты | `tests/conftest.py`, значения-заглушки до импорта приложения |

В compose `PUBLIC_URL` собирается как `${PUBLIC_SCHEME}://portal.${BASE_DOMAIN}`,
`HOME_URL` — как `${PUBLIC_SCHEME}://home.${BASE_DOMAIN}`, `ALLOW_INDEXING` — из
`PORTAL_ALLOW_INDEXING` (по умолчанию `false`). На проде для индексации нужно
`PORTAL_ALLOW_INDEXING=true`.
