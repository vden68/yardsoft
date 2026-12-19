# portal — публичный сайт-витрина посёлка

Для гостей, покупателей участков и поисковиков. Открыт без входа, Keycloak не использует;
кнопка «Войти» ведёт в кабинет жителя (`HOME_URL`).
Адрес: `http://portal.localhost` (dev), `portal.<домен>` (прод).
Голый домен и `www.` перенаправляются сюда (301).

SEO: meta description, canonical, Open Graph, `robots.txt`, `sitemap.xml`.
Индексация включается только на проде (`ALLOW_INDEXING=true`); иначе `noindex` и `Disallow: /`.
Новые публичные страницы добавляйте в `SITEMAP_PATHS` (`src/portal/routers/seo.py`).

```bash
uv sync                 # зависимости
uv run pytest           # тесты
uv run ruff check .     # линтер
```

Миграции (из корня репозитория, при запущенном `make dev`):

```bash
make revision s=portal m="create news"
make migrate s=portal
```

## Документация

Подробное описание сервиса — в [docs/index.md](docs/index.md); журнал изменений документации —
в [docs/log.md](docs/log.md).
